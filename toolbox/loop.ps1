# loop: reusable reference template
$ErrorActionPreference = "Stop"
try {
    Write-Host "START $(Get-Date -Format o)"
    # CHANGE THIS LIST
    $Items = @('alpha', 'beta', 'gamma')
    foreach ($Item in $Items) {
        # INSERT YOUR CODE HERE
        Write-Host $Item
    }
    Write-Host "COMPLETE"
    exit 0
}
catch {
    [Console]::Error.WriteLine($_.ToString())
    exit 1
}
