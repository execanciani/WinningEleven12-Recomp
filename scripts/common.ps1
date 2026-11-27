$ErrorActionPreference = 'Stop'
Set-StrictMode -Version Latest

$script:ProjectRoot = Split-Path -Parent $PSScriptRoot
$script:UpstreamRoot = Join-Path $script:ProjectRoot 'third_party\ps2-native-recomp'

function Get-DiscImage {
    param([string]$Path)
    if ($Path) {
        return (Resolve-Path -LiteralPath $Path).Path
    }
    $images = @(Get-ChildItem -LiteralPath (Join-Path $script:ProjectRoot 'original') -File |
        Where-Object { $_.Extension.ToLowerInvariant() -in @('.iso', '.bin', '.cue', '.zip', '.7z', '.chd') })
    if ($images.Count -eq 0) { throw 'No disc image found under original/.' }
    if ($images.Count -gt 1) { throw 'More than one disc image found; pass -DiscImage explicitly.' }
    return $images[0].FullName
}

function Assert-Upstream {
    if (-not (Test-Path -LiteralPath (Join-Path $script:UpstreamRoot 'scripts\port.sh'))) {
        throw 'third_party/ps2-native-recomp is missing. Run scripts/setup.ps1.'
    }
}

function Import-PortableEnvironment {
    $environment = Join-Path $script:UpstreamRoot 'tools\portable\env.ps1'
    if (-not (Test-Path -LiteralPath $environment)) {
        throw 'Portable toolchain is missing. Run scripts/setup.ps1.'
    }
    # powershell.exe -ExecutionPolicy Bypass conveys the process policy through this
    # variable. The upstream clean-room environment removes unlisted variables.
    . $environment -Keep @('PS2_JOBS', 'PS2_SCALE', 'PS2_PORT_STOP', 'PSExecutionPolicyPreference')
}

function Convert-ToBashPath {
    param([Parameter(Mandatory)][string]$Path)
    return ([IO.Path]::GetFullPath($Path) -replace '\\', '/')
}

