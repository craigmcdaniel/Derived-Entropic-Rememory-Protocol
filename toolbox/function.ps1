# function: reusable reference template
$ErrorActionPreference = "Stop"
try {
    Write-Host "START $(Get-Date -Format o)"
    function Convert-Sample {
        param([string]$Value)
        # INSERT YOUR FUNCTION LOGIC HERE
        return $Value.ToUpperInvariant()
    }
    Convert-Sample -Value 'sample'
    Write-Host "COMPLETE"
    exit 0
}
catch {
    [Console]::Error.WriteLine($_.ToString())
    exit 1
}
