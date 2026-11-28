# file_read: reusable reference template
$ErrorActionPreference = "Stop"
try {
    Write-Host "START $(Get-Date -Format o)"
    # CHANGE THIS PATH
    $Path = 'sample.txt'
    foreach ($Line in Get-Content -LiteralPath $Path) {
        # INSERT YOUR CODE HERE
        Write-Host $Line
    }
    Write-Host "COMPLETE"
    exit 0
}
catch {
    [Console]::Error.WriteLine($_.ToString())
    exit 1
}
