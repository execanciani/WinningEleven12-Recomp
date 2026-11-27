param([string]$DiscImage)

. (Join-Path $PSScriptRoot 'common.ps1')
Assert-Upstream
$image = Get-DiscImage $DiscImage
& (Join-Path $PSScriptRoot 'extract.ps1') -DiscImage $image
$python = (Get-Command python -ErrorAction Stop).Source
$discTool = Join-Path $script:UpstreamRoot 'scripts\disc.py'
$listing = Join-Path $script:ProjectRoot 'logs\iso-file-list.txt'
$elfJson = Join-Path $script:ProjectRoot 'logs\elf-info.json'
New-Item -ItemType Directory -Force (Split-Path $listing), (Join-Path $script:ProjectRoot 'docs') | Out-Null

& $python -X utf8 -I $discTool list $image | Set-Content -LiteralPath $listing -Encoding utf8
if ($LASTEXITCODE -ne 0) { throw 'Disc inventory failed.' }
$system = Join-Path $script:ProjectRoot 'extracted\disc\SYSTEM.CNF'
$boot = [regex]::Match((Get-Content -LiteralPath $system -Raw), '(?im)^\s*BOOT2\s*=\s*cdrom0:\s*[\\/]*(?<file>[^;\r\n]+)').Groups['file'].Value.Trim()
$elf = Join-Path $script:ProjectRoot "extracted\elf\$boot"
& $python -X utf8 (Join-Path $script:ProjectRoot 'tools\analyzer\elf_info.py') $elf --output $elfJson
if ($LASTEXITCODE -ne 0) { throw 'ELF analysis failed.' }
& $python -X utf8 (Join-Path $script:ProjectRoot 'tools\analyzer\write_reports.py') --image $image --system $system --listing $listing --elf-json $elfJson --docs (Join-Path $script:ProjectRoot 'docs')
if ($LASTEXITCODE -ne 0) { throw 'Report generation failed.' }
Write-Host 'Analysis complete. See docs/ISO_ANALYSIS.md, docs/EXECUTABLE_ANALYSIS.md and docs/ASSET_FORMATS.md.'
