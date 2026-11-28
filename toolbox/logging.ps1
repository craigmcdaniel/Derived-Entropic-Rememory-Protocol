# logging: reusable reference template
$ErrorActionPreference = "Stop"
try {
    Write-Host "START $(Get-Date -Format o)"
    function Write-Log {
        param([string]$Message)
        Write-Host "$(Get-Date -Format o) $Message"
    }
    Write-Log 'Starting'
    # INSERT YOUR CODE HERE
    Write-Log 'Finished'
    Write-Host "COMPLETE"
    exit 0
}
catch {
    [Console]::Error.WriteLine($_.ToString())
    exit 1
}
