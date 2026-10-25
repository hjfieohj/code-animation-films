param([string]$Output = '发条小城-快乐可以分享.mp4')
$ErrorActionPreference = 'Stop'
Set-Location -LiteralPath $PSScriptRoot
if (-not $env:HYPERFRAMES_BROWSER_PATH) {
 $clockBrowser = Join-Path $env:LOCALAPPDATA 'ms-playwright/chromium_headless_shell-1208/chrome-headless-shell-win64/chrome-headless-shell.exe'
 if (-not (Test-Path -LiteralPath $clockBrowser)) { throw '请将 HYPERFRAMES_BROWSER_PATH 指向独立 chrome-headless-shell.exe。' }
 $env:HYPERFRAMES_BROWSER_PATH = $clockBrowser
}
npx --yes hyperframes@0.8.193 check
if ($LASTEXITCODE -ne 0) { throw '检查未通过，停止渲染。' }
npx --yes hyperframes@0.8.193 render --fps 24 --quality delivery --crf 22 --workers 1 --output $Output
if ($LASTEXITCODE -ne 0) { throw '渲染失败，查看日志。' }
