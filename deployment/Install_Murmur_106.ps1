[CmdletBinding()]
param([Parameter(Mandatory=$true)][string]$InstallDirectory)
$ErrorActionPreference = 'Stop'
$source = $PSScriptRoot
$destination = [IO.Path]::GetFullPath($InstallDirectory)
if ($destination -eq [IO.Path]::GetFullPath($source)) { throw 'Choose an install directory outside the release folder.' }
if ($destination.StartsWith(([IO.Path]::GetFullPath($source).TrimEnd('\') + '\'), [StringComparison]::OrdinalIgnoreCase)) {
    throw 'Choose an install directory outside the release folder.'
}
foreach ($required in @('MurmurBridge\MurmurBridge.exe','Handy\handy.exe','Launch_Murmur_106.ps1')) {
    if (-not (Test-Path -LiteralPath (Join-Path $source $required) -PathType Leaf)) { throw "Release file missing: $required" }
}
$activeHandyPath = Join-Path $destination 'Handy\handy.exe'
$runningTarget = @(Get-CimInstance Win32_Process -Filter "Name = 'handy.exe'" |
    Where-Object {
        $_.ExecutablePath -and
        [StringComparer]::OrdinalIgnoreCase.Equals([IO.Path]::GetFullPath($_.ExecutablePath), $activeHandyPath)
    })
if ($runningTarget.Count) {
    throw "The portable Handy at the selected destination is running. Close that instance before updating: $activeHandyPath"
}
New-Item -ItemType Directory -Path $destination -Force | Out-Null
foreach ($item in Get-ChildItem -LiteralPath $source -Force) {
    if ($item.Name -notin @('Install_Murmur_106.ps1')) {
        Copy-Item -LiteralPath $item.FullName -Destination $destination -Recurse -Force
    }
}
Write-Host "Installed Murmur Slice 106 to: $destination"
Write-Host 'Personal vocabulary remains in %LOCALAPPDATA%\Murmur and is preserved across upgrades.'
Write-Host "Launch explicitly with: powershell.exe -NoProfile -ExecutionPolicy Bypass -File `"$destination\Launch_Murmur_106.ps1`""
