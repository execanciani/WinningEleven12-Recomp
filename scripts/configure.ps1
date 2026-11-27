. (Join-Path $PSScriptRoot 'common.ps1')
Import-PortableEnvironment
Push-Location $script:ProjectRoot
try {
    & cmake --preset windows
    if ($LASTEXITCODE -ne 0) { throw 'CMake orchestration configure failed.' }
} finally { Pop-Location }

