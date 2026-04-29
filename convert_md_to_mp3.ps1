param(
    [Parameter(Mandatory = $true)]
    [string]$InputMd,

    [string]$OutputMp3 = ""
)

$ErrorActionPreference = "Stop"

if (-not (Test-Path $InputMd)) {
    throw "Input file not found: $InputMd"
}

if ([string]::IsNullOrWhiteSpace($OutputMp3)) {
    $dir = Split-Path -Parent $InputMd
    $name = [System.IO.Path]::GetFileNameWithoutExtension($InputMd)
    $OutputMp3 = Join-Path $dir ($name + ".mp3")
}

$ffmpegCmd = Get-Command ffmpeg -ErrorAction SilentlyContinue
if (-not $ffmpegCmd) {
    throw "ffmpeg not found in PATH. Run install_ffmpeg_user.ps1 first."
}

$text = Get-Content -Path $InputMd -Raw -Encoding UTF8
if ([string]::IsNullOrWhiteSpace($text)) {
    throw "Input markdown is empty."
}

Add-Type -AssemblyName System.Speech
$synth = New-Object System.Speech.Synthesis.SpeechSynthesizer

# Prefer Russian voice if available
$ruVoice = $synth.GetInstalledVoices() |
    ForEach-Object { $_.VoiceInfo } |
    Where-Object { $_.Culture.Name -like "ru-*" } |
    Select-Object -First 1

if ($ruVoice) {
    $synth.SelectVoice($ruVoice.Name)
}

$synth.Rate = 0
$synth.Volume = 100

$tmpWav = [System.IO.Path]::Combine([System.IO.Path]::GetTempPath(), [System.IO.Path]::GetRandomFileName() + ".wav")
$synth.SetOutputToWaveFile($tmpWav)
$synth.Speak($text)
$synth.Dispose()

try {
    & ffmpeg -y -i $tmpWav -codec:a libmp3lame -q:a 3 $OutputMp3 | Out-Null
}
finally {
    if (Test-Path $tmpWav) {
        Remove-Item $tmpWav -Force
    }
}

Write-Host "MP3 created: $OutputMp3" -ForegroundColor Green
