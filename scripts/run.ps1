param(
    [switch]$Headless,
    [ValidateRange(0, 1000000)][int]$Frames = 0
)

. (Join-Path $PSScriptRoot 'common.ps1')

# EE live recompilation configuration
if (-not $Headless) {
    $env:PS2_EE_LIVE_FOCUS = "1"
}

$game = Join-Path $script:UpstreamRoot 'games\winning-eleven-12-plus'
$system = Join-Path $game 'disc\SYSTEM.CNF'
if (-not (Test-Path -LiteralPath $system)) { throw 'Game build is missing. Run scripts/build.ps1 first.' }
$runner = Join-Path $script:ProjectRoot 'dist\WinningEleven12.exe'
if (-not (Test-Path -LiteralPath $runner)) { $runner = Join-Path $script:UpstreamRoot 'build\native-winning-eleven-12-plus\ps2run.exe' }
if (-not (Test-Path -LiteralPath $runner)) { throw 'WinningEleven12.exe is not built.' }
$saveDir = Join-Path $script:ProjectRoot 'saves'
$logDir = Join-Path $script:ProjectRoot 'logs'
New-Item -ItemType Directory -Force $saveDir, $logDir | Out-Null
$arguments = @(
    '--disc', (Join-Path $game 'disc.iso'),
    '--game-dir', $game,
    '--memcard', (Join-Path $saveDir 'winning-eleven-12-plus.ps2'),
    '--misses', (Join-Path $logDir 'run-misses.txt')
)
if (-not $Headless) { $arguments += '--window' }
if ($Headless -and $Frames -eq 0) { $Frames = 600 }
if ($Frames -gt 0) { $arguments += @('--frames', "$Frames") }
$global:LASTEXITCODE = 0
& $runner @arguments
exit $LASTEXITCODE

