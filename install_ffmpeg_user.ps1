param(
    [string]$InstallDir = "$env:LOCALAPPDATA\ffmpeg"
)

$ErrorActionPreference = "Stop"

function Write-Ok($msg) { Write-Host "[OK] $msg" -ForegroundColor Green }
function Write-Info($msg) { Write-Host "[..] $msg" -ForegroundColor Cyan }
function Write-WarnMsg($msg) { Write-Host "[!!] $msg" -ForegroundColor Yellow }

Write-Info "Checking existing ffmpeg in PATH..."
$cmd = Get-Command ffmpeg -ErrorAction SilentlyContinue
if ($cmd) {
    Write-Ok "ffmpeg already available: $($cmd.Source)"
    exit 0
}

New-Item -ItemType Directory -Path $InstallDir -Force | Out-Null
$zipPath = Join-Path $InstallDir "ffmpeg-release-essentials.zip"
$extractPath = Join-Path $InstallDir "unpacked"

Write-Info "Downloading ffmpeg (official gyan.dev build)..."
Invoke-WebRequest `
    -Uri "https://www.gyan.dev/ffmpeg/builds/ffmpeg-release-essentials.zip" `
    -OutFile $zipPath

if (Test-Path $extractPath) {
    Remove-Item $extractPath -Recurse -Force
}

Write-Info "Extracting archive..."
Expand-Archive -Path $zipPath -DestinationPath $extractPath -Force

$ffmpegExe = Get-ChildItem -Path $extractPath -Recurse -Filter "ffmpeg.exe" | Select-Object -First 1
if (-not $ffmpegExe) {
    throw "ffmpeg.exe not found after extraction."
}

$binDir = Split-Path -Parent $ffmpegExe.FullName
Write-Info "Adding to user PATH: $binDir"

$userPath = [Environment]::GetEnvironmentVariable("Path", "User")
if (-not $userPath) { $userPath = "" }

$parts = $userPath -split ";" | Where-Object { $_.Trim() -ne "" }
if ($parts -contains $binDir) {
    Write-Ok "PATH already contains ffmpeg directory."
}
else {
    $newPath = ($parts + $binDir) -join ";"
    [Environment]::SetEnvironmentVariable("Path", $newPath, "User")
    Write-Ok "User PATH updated."
}

Write-WarnMsg "Close and reopen terminal/IDE to refresh PATH."
Write-Ok "ffmpeg installed for current user."
