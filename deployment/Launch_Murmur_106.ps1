[CmdletBinding()]
param([int]$Port = 7335, [switch]$Status)
$ErrorActionPreference = 'Stop'
$root = $PSScriptRoot
$bridge = Join-Path $root 'MurmurBridge\MurmurBridge.exe'
$handy = Join-Path $root 'Handy\handy.exe'
$uri = "http://127.0.0.1:$Port/v1/models"
function Get-MurmurModels {
    try { return @((Invoke-RestMethod -Uri $uri -TimeoutSec 2).data | ForEach-Object { $_.id }) }
    catch { return @() }
}
function Get-HandyClassification([string]$ExecutablePath) {
    if (-not $ExecutablePath) { return 'Other/original Handy' }
    $processPath = [IO.Path]::GetFullPath($ExecutablePath)
    if ([StringComparer]::OrdinalIgnoreCase.Equals($processPath, [IO.Path]::GetFullPath($handy)) -or
        $processPath -match '(?i)\\Programs\\Murmur\\Handy\\handy\.exe$' -or
        $processPath -match '(?i)\\Murmur_Portable_[^\\]+\\Handy\\handy\.exe$') {
        return 'Installed Murmur Handy'
    }
    return 'Other/original Handy'
}
function Get-LauncherStatus {
    $running = @(Get-CimInstance Win32_Process -Filter "Name = 'handy.exe'")
    if (-not $running.Count) { Write-Output 'Handy: no instance running' }
    foreach ($process in $running) {
        $label = Get-HandyClassification $process.ExecutablePath
        $role = if ($process.CommandLine -match '(?i)(transcrib|whisper|worker)') { 'worker (command line indicates transcription/worker)' } else { 'main or role not established by command line' }
        Write-Output ("Handy: {0}; PID {1}; {2}; {3}" -f $label, $process.ProcessId, $process.ExecutablePath, $role)
    }
    $models = @(Get-MurmurModels)
    if ($models -contains 'murmur-direct') {
        Write-Output "Bridge: available at $uri; murmur-direct advertised"
    } else {
        $listener = Get-NetTCPConnection -State Listen -LocalPort $Port -ErrorAction SilentlyContinue
        if ($listener) { Write-Output "Bridge: unavailable; port $Port occupied by an unexpected/unidentified service" }
        else { Write-Output "Bridge: unavailable; port $Port has no responding Murmur service" }
    }
}
if ($Status) { Get-LauncherStatus; exit 0 }
if (-not (Test-Path -LiteralPath $bridge -PathType Leaf) -or -not (Test-Path -LiteralPath $handy -PathType Leaf)) { throw 'Portable release is incomplete.' }
$running = @(Get-CimInstance Win32_Process -Filter "Name = 'handy.exe'")
if ($running.Count) {
    $installed = @($running | Where-Object { (Get-HandyClassification $_.ExecutablePath) -eq 'Installed Murmur Handy' })
    if ($installed.Count) {
        Write-Host "Installed Murmur Handy is already running (PID $($installed[0].ProcessId)); leaving it untouched."
        exit 0
    }
    $running | Select-Object ProcessId,ExecutablePath | Format-Table -AutoSize
    throw 'Another Handy instance is already running. Nothing was launched.'
}
$models = @(Get-MurmurModels)
if ($models -notcontains 'murmur-direct') {
    $listener = Get-NetTCPConnection -State Listen -LocalPort $Port -ErrorAction SilentlyContinue
    if ($listener) { throw "Port $Port is occupied by a service that did not identify itself as Murmur. Nothing was launched." }
    $data = Join-Path $env:LOCALAPPDATA 'Murmur'
    New-Item -ItemType Directory -Path $data -Force | Out-Null
    $env:MURMUR_DATA_DIR = $data
    Start-Process -FilePath $bridge -ArgumentList @('--port', "$Port") -WorkingDirectory $root -WindowStyle Hidden
    for ($i=0; $i -lt 40; $i++) {
        Start-Sleep -Milliseconds 250
        $models = @(Get-MurmurModels)
        if ($models -contains 'murmur-direct') { break }
    }
}
if ($models -notcontains 'murmur-direct') { throw 'Murmur did not identify at the requested local port. Handy was not started.' }
Start-Process -FilePath $handy -WorkingDirectory (Split-Path $handy -Parent)
Write-Host "Started portable Handy: $handy"
Write-Host "Murmur bridge endpoint: $uri"

