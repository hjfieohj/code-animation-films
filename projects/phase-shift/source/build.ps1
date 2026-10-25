param([string]$Output = '相变-PHASE-SHIFT.mp4',[switch]$RebuildAudio)
$ErrorActionPreference='Stop'
Set-Location -LiteralPath $PSScriptRoot
if (-not $env:HYPERFRAMES_BROWSER_PATH) {
 $phaseBrowser=Join-Path $env:LOCALAPPDATA 'ms-playwright/chromium_headless_shell-1208/chrome-headless-shell-win64/chrome-headless-shell.exe'
 if (-not (Test-Path -LiteralPath $phaseBrowser)) { throw '请通过HYPERFRAMES_BROWSER_PATH指定独立chrome-headless-shell.exe。' }
 $env:HYPERFRAMES_BROWSER_PATH=$phaseBrowser
}
if ($RebuildAudio) { python build_audio.py; if ($LASTEXITCODE -ne 0) { throw '配乐生成失败。' } }
npx --yes hyperframes@0.8.199 check
if ($LASTEXITCODE -ne 0) { throw '检查失败，停止渲染。' }
npx --yes hyperframes@0.8.199 render --fps 30 --quality delivery --crf 20 --workers 1 --output $Output
if ($LASTEXITCODE -ne 0) { throw '渲染失败。' }
