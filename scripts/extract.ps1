param([string]$DiscImage)

. (Join-Path $PSScriptRoot 'common.ps1')
Assert-Upstream
$image = Get-DiscImage $DiscImage
$python = (Get-Command python -ErrorAction Stop).Source
$discTool = Join-Path $script:UpstreamRoot 'scripts\disc.py'
$discOut = Join-Path $script:ProjectRoot 'extracted\disc'
$elfOut = Join-Path $script:ProjectRoot 'extracted\elf'
$moduleOut = Join-Path $script:ProjectRoot 'extracted\modules'
New-Item -ItemType Directory -Force $discOut, $elfOut, $moduleOut | Out-Null

& $python -X utf8 -I $discTool extract $image $discOut SYSTEM.CNF
if ($LASTEXITCODE -ne 0) { throw 'Could not extract SYSTEM.CNF.' }
$system = Get-Content -LiteralPath (Join-Path $discOut 'SYSTEM.CNF') -Raw
$match = [regex]::Match($system, '(?im)^\s*BOOT2\s*=\s*cdrom0:\s*[\\/]*(?<file>[^;\r\n]+)')
if (-not $match.Success) { throw 'SYSTEM.CNF does not contain a valid BOOT2 entry.' }
$bootName = $match.Groups['file'].Value.Trim()
if ($bootName.IndexOfAny([IO.Path]::GetInvalidFileNameChars()) -ge 0 -or $bootName -match '[\\/]') {
    throw "Unsafe BOOT2 filename: $bootName"
}
& $python -X utf8 -I $discTool extract $image $elfOut $bootName
if ($LASTEXITCODE -ne 0) { throw 'Could not extract the boot ELF.' }
& $python -X utf8 -I $discTool extract $image $moduleOut 'IOP/*.IRX' 'IOP/*.IMG'
if ($LASTEXITCODE -ne 0) { throw 'Could not extract IOP modules.' }
Write-Host "Extracted boot ELF $bootName and IOP modules."

