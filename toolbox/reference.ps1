# reference: reusable reference template
$ErrorActionPreference = "Stop"
try {
    Write-Host "START $(Get-Date -Format o)"
    # CHANGE THESE VARIABLES
    $ScriptName = 'Reference script'
    Write-Host $ScriptName
    # INSERT YOUR CODE HERE
    # END USER IMPLEMENTATION
    Write-Host "COMPLETE"
    exit 0
}
catch {
    [Console]::Error.WriteLine($_.ToString())
    exit 1
}
