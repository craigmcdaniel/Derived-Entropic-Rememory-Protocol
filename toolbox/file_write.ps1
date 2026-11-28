# file_write: reusable reference template
$ErrorActionPreference = "Stop"
try {
    Write-Host "START $(Get-Date -Format o)"
    # CHANGE THESE VARIABLES
    $Path = 'output.txt'
    $Content = 'INSERT YOUR TEXT HERE'
    New-Item -ItemType File -Path $Path -Value $Content -ErrorAction Stop | Out-Null
    Write-Host "COMPLETE"
    exit 0
}
catch {
    [Console]::Error.WriteLine($_.ToString())
    exit 1
}
