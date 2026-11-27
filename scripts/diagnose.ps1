. (Join-Path $PSScriptRoot 'common.ps1')
Write-Host 'Project root:' $script:ProjectRoot
Write-Host 'OS:' ([Environment]::OSVersion.VersionString)
foreach ($name in @('python', 'git', 'cmake', 'ninja', 'clang++')) {
    $command = Get-Command $name -ErrorAction SilentlyContinue
    Write-Host ($name + ':') $(if ($command) { $command.Source } else { 'not on current PATH' })
}
$image = Get-DiscImage
Write-Host 'Disc:' $image
Get-FileHash -Algorithm SHA256 -LiteralPath $image | Format-List
$logRoot = Join-Path $script:UpstreamRoot 'games\winning-eleven-12-plus'
if (Test-Path -LiteralPath $logRoot) {
    Get-ChildItem -LiteralPath $logRoot -Recurse -File -Include '*.log','report*.txt' |
        Sort-Object LastWriteTime -Descending | Select-Object -First 10 FullName,Length,LastWriteTime | Format-Table -AutoSize
}

