[CmdletBinding()]
param(
    [string]$MurmurRepo,
    [string]$HandyRelease,
    [string]$OutputDirectory
)
$ErrorActionPreference = 'Stop'
if (-not $MurmurRepo) { $MurmurRepo = Split-Path $PSScriptRoot -Parent }
if (-not $HandyRelease) { $HandyRelease = Join-Path $PSScriptRoot 'Handy_Murmur_099' }
if (-not $OutputDirectory) { $OutputDirectory = Join-Path $PSScriptRoot 'Murmur_Portable_106' }
$python = Get-Command python.exe -CommandType Application -ErrorAction Stop | Select-Object -First 1 -ExpandProperty Source
& $python -m PyInstaller --version
if ($LASTEXITCODE -ne 0) { throw 'PyInstaller is required. Install with: python -m pip install pyinstaller' }
foreach ($path in @((Join-Path $HandyRelease 'handy.exe'), (Join-Path $HandyRelease 'LICENSE'),
    (Join-Path $MurmurRepo 'runtime\handy_bridge.py'), (Join-Path $MurmurRepo 'references\intent_reference.md'),
    (Join-Path $MurmurRepo 'docs\murmur-intent-reference.md'), (Join-Path $MurmurRepo 'skills'),
    (Join-Path $MurmurRepo 'LICENSE'), (Join-Path $MurmurRepo 'README.md'),
    (Join-Path $MurmurRepo 'THIRD_PARTY_NOTICES.md'), (Join-Path $MurmurRepo 'docs\quick-start.md'),
    (Join-Path $MurmurRepo 'docs\architecture.md'), (Join-Path $MurmurRepo 'docs\configuration.md'),
    (Join-Path $MurmurRepo 'docs\troubleshooting.md'), (Join-Path $MurmurRepo 'docs\release-notes.md'),
    (Join-Path $MurmurRepo 'docs\xqc-patch.md'), (Join-Path $MurmurRepo 'CONTRIBUTING.md'))) {
    if (-not (Test-Path -LiteralPath $path)) { throw "Required package input missing: $path" }
}
$parent = Split-Path $OutputDirectory -Parent
$name = Split-Path $OutputDirectory -Leaf
$buildWork = Join-Path $env:TEMP ('murmur106-build-' + [guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Path $buildWork -Force | Out-Null
try {
    & $python -m PyInstaller --noconfirm --clean --onedir --contents-directory _internal --name MurmurBridge `
      --distpath (Join-Path $buildWork 'dist') --workpath (Join-Path $buildWork 'work') --specpath $buildWork `
      --paths (Join-Path $MurmurRepo 'runtime') `
      --add-data ((Join-Path $MurmurRepo 'references\intent_reference.md') + ';references') `
      --add-data ((Join-Path $MurmurRepo 'docs\murmur-intent-reference.md') + ';docs') `
      --add-data ((Join-Path $MurmurRepo 'skills') + ';skills') `
      --add-data ((Join-Path $MurmurRepo 'runtime\review') + ';runtime\review') `
      (Join-Path $MurmurRepo 'runtime\handy_bridge.py')
    if ($LASTEXITCODE -ne 0) { throw "PyInstaller failed with exit code $LASTEXITCODE" }
    $stage = Join-Path $buildWork 'release'
    New-Item -ItemType Directory -Path $stage | Out-Null
    Copy-Item -LiteralPath (Join-Path $buildWork 'dist\MurmurBridge') -Destination (Join-Path $stage 'MurmurBridge') -Recurse
    Copy-Item -LiteralPath $HandyRelease -Destination (Join-Path $stage 'Handy') -Recurse
    Copy-Item -LiteralPath (Join-Path $PSScriptRoot 'Install_Murmur_106.ps1') -Destination $stage
    Copy-Item -LiteralPath (Join-Path $PSScriptRoot 'Launch_Murmur_106.ps1') -Destination $stage
    Copy-Item -LiteralPath (Join-Path $PSScriptRoot 'slice_106_portable_release.md') -Destination (Join-Path $stage 'README_Slice106.md')
    foreach ($file in @('LICENSE', 'README.md', 'THIRD_PARTY_NOTICES.md', 'CONTRIBUTING.md')) {
        Copy-Item -LiteralPath (Join-Path $MurmurRepo $file) -Destination $stage
    }
    $docs = Join-Path $stage 'docs'
    New-Item -ItemType Directory -Path $docs | Out-Null
    foreach ($file in @('quick-start.md', 'architecture.md', 'configuration.md', 'troubleshooting.md', 'release-notes.md', 'xqc-patch.md')) {
        Copy-Item -LiteralPath (Join-Path $MurmurRepo ('docs\' + $file)) -Destination $docs
    }
    New-Item -ItemType Directory -Path $parent -Force | Out-Null
    if (Test-Path -LiteralPath $OutputDirectory) {
        throw "Output directory already exists; choose a new OutputDirectory to preserve prior files: $OutputDirectory"
    }
    Move-Item -LiteralPath $stage -Destination $OutputDirectory
    Write-Host "Portable distribution built: $OutputDirectory"
    Write-Host 'The staged Handy executable and its native files are copied without launching or modifying the installed Handy.'
} finally { Remove-Item -LiteralPath $buildWork -Recurse -Force -ErrorAction SilentlyContinue }
