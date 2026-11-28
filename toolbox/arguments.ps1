# arguments: reusable reference template
param([string]$Name = 'sample')
$ErrorActionPreference = "Stop"
try {
    Write-Host "START $(Get-Date -Format o)"
    # INSERT YOUR CODE HERE
    Write-Host $Name
    Write-Host "COMPLETE"
    exit 0
}
catch {
    [Console]::Error.WriteLine($_.ToString())
    exit 1
}
