param([switch]$Runtime)

. (Join-Path $PSScriptRoot 'common.ps1')
& python -X utf8 -m unittest discover -s (Join-Path $script:ProjectRoot 'tests') -v
if ($LASTEXITCODE -ne 0) { throw 'Project unit tests failed.' }
if ($Runtime) {
    Import-PortableEnvironment
    $build = Join-Path $script:UpstreamRoot 'build\tools'
    if (-not (Test-Path -LiteralPath (Join-Path $build 'build.ninja'))) { throw 'Runtime tests require a completed setup.' }
    & ninja -C $build
    if ($LASTEXITCODE -ne 0) { throw 'Upstream runtime test build failed.' }
}

