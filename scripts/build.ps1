param(
    [string]$DiscImage,
    [switch]$NoExplore,
    [switch]$SkipAnalysis
)

$ErrorActionPreference = 'Stop'
if (-not $SkipAnalysis) { & (Join-Path $PSScriptRoot 'analyze.ps1') -DiscImage $DiscImage }
& (Join-Path $PSScriptRoot 'recompile.ps1') -DiscImage $DiscImage -NoExplore:$NoExplore

