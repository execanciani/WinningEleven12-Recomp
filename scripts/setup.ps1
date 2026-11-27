param([switch]$SkipRuntimeDependencies)

. (Join-Path $PSScriptRoot 'common.ps1')
$commit = '72f40bcf6ab4be361ec0d4f9bc240066522db981'
if (-not (Test-Path -LiteralPath $script:UpstreamRoot)) {
    New-Item -ItemType Directory -Force (Split-Path $script:UpstreamRoot) | Out-Null
    & git clone --filter=blob:none --no-checkout https://github.com/exoteric33/ps2-native-recomp.git $script:UpstreamRoot
    if ($LASTEXITCODE -ne 0) { throw 'Could not clone ps2-native-recomp.' }
    & git -C $script:UpstreamRoot checkout $commit
    if ($LASTEXITCODE -ne 0) { throw "Could not check out $commit." }
}

$portable = Join-Path $script:UpstreamRoot 'scripts\portable.ps1'
& powershell.exe -NoProfile -ExecutionPolicy Bypass -File $portable
if ($LASTEXITCODE -ne 0) { throw 'Portable toolchain setup failed.' }
if (-not $SkipRuntimeDependencies) {
    Import-PortableEnvironment
    Push-Location $script:UpstreamRoot
    try {
        & bash scripts/setup.sh --native-only
        if ($LASTEXITCODE -ne 0) { throw 'Native runtime dependency setup failed.' }
    } finally { Pop-Location }
}
Write-Host "Setup complete at commit $commit."

