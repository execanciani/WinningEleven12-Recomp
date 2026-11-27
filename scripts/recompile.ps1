param(
    [string]$DiscImage,
    [switch]$NoExplore,
    [ValidateRange(1, 1000000)][int]$Frames = 3600,
    [ValidateRange(1, 100)][int]$Rounds = 8
)

. (Join-Path $PSScriptRoot 'common.ps1')
Assert-Upstream
Import-PortableEnvironment
$image = Convert-ToBashPath (Get-DiscImage $DiscImage)
$arguments = @('scripts/port.sh', 'winning-eleven-12-plus', $image, '--native-only', '--frames', "$Frames", '--rounds', "$Rounds")
if ($NoExplore) { $arguments += '--no-explore' }
Push-Location $script:UpstreamRoot
try {
    & bash @arguments
    if ($LASTEXITCODE -ne 0) { throw "Recompilation pipeline failed with exit code $LASTEXITCODE." }
} finally { Pop-Location }

& (Join-Path $PSScriptRoot 'package.ps1')

