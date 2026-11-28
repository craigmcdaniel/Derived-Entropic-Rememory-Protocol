# json_read: reusable reference template
$ErrorActionPreference = "Stop"
try {
    Write-Host "START $(Get-Date -Format o)"
    # CHANGE THIS PATH
    $Data = Get-Content -LiteralPath 'sample.json' -Raw | ConvertFrom-Json
    # INSERT YOUR CODE HERE
    $Data | ConvertTo-Json -Depth 20
    Write-Host "COMPLETE"
    exit 0
}
catch {
    [Console]::Error.WriteLine($_.ToString())
    exit 1
}
