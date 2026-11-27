. (Join-Path $PSScriptRoot 'common.ps1')
$native = Join-Path $script:UpstreamRoot 'build\native-winning-eleven-12-plus'
$runner = Join-Path $native 'ps2run.exe'
if (-not (Test-Path -LiteralPath $runner)) { throw 'Native runner is not built yet.' }
$dist = Join-Path $script:ProjectRoot 'dist'
New-Item -ItemType Directory -Force $dist | Out-Null
Copy-Item -LiteralPath $runner -Destination (Join-Path $dist 'WinningEleven12.exe') -Force
Get-ChildItem -LiteralPath $native -Filter '*.dll' -File | Copy-Item -Destination $dist -Force
@'
This local output was derived from a user-supplied commercial disc image.
Do not redistribute the executable, disc image, generated game code, or game assets without authorization.
Use scripts/run.ps1 from the project root so the required local disc path is supplied.
'@ | Set-Content -LiteralPath (Join-Path $dist 'LOCAL_ONLY.txt') -Encoding utf8
Write-Host "Local executable: $dist\WinningEleven12.exe"

