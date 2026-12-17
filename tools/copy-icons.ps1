<#
Copies the icons the game data uses from Genshin Planner's icon cache into this repo's
icons folder (for the first upload). Run from the repo folder:

    powershell -ExecutionPolicy Bypass -File tools\copy-icons.ps1
    powershell -ExecutionPolicy Bypass -File tools\copy-icons.ps1 -From "D:\GenshinPlanner\data\icons"

-From defaults to %AppData%\GenshinPlanner\icons; use the portable build's data\icons
folder if that's what you run.
#>
param([string]$From = (Join-Path $env:APPDATA "GenshinPlanner\icons"))

$repo = Split-Path -Parent $PSScriptRoot
$list = Get-Content (Join-Path $repo "data\genshinplanner_icons.json") -Raw | ConvertFrom-Json
$to = Join-Path $repo "icons"
New-Item -ItemType Directory -Force -Path $to | Out-Null

$copied = 0; $had = 0; $missing = @()
foreach ($name in $list.icons) {
    $dest = Join-Path $to "$name.png"
    if (Test-Path $dest) { $had++; continue }
    $src = Join-Path $From "$name.png"
    if (Test-Path $src) { Copy-Item $src $dest; $copied++ } else { $missing += $name }
}
Write-Host "Copied $copied, already there $had, not in the cache $($missing.Count) (of $($list.icons.Count))."
if ($missing.Count -gt 0) {
    Write-Host "Not in the cache (the Icons action will try to download these):"
    $missing | ForEach-Object { Write-Host "  $_" }
}
