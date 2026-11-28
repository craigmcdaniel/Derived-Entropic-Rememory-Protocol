# Personal scripting toolbox

## Workflow
1. Preserve the gold template. Copy and rename it before editing.
2. Open the copy in your editor. Find CHANGE or INSERT comments.
3. Python: keep imports and helper functions outside main; indent executable code inside main. PowerShell: keep param() first and put executable code inside try.
4. Preserve original course examples separately. Adapt existing entry points rather than nesting them blindly.
5. Run from the toolbox directory with `python reference.py` or `pwsh -NoProfile -File ./reference.ps1` (Windows PowerShell: `powershell -NoProfile -File .\reference.ps1`). Do not dot-source these templates: they contain exit statements.
6. Check exit status: PowerShell `$LASTEXITCODE`; Bash `echo $?`.

## Template index
| Template | Purpose |
|---|---|
| reference | General script scaffold |
| file_read | Read lines from a text file |
| file_write | Create a new text file without overwriting |
| loop | Iterate over a list |
| function | Define and call a reusable function |
| json_read | Parse and display JSON |
| logging | Timestamped progress messages |
| arguments | Noninteractive command-line parameters |
| path_check | Validate an input file |

Each template has a .py and .ps1 version. Sample paths are relative to the working directory. The file_write example intentionally fails if output.txt exists. No third-party packages required. Python syntax checked; PowerShell runtime validation depends on availability. These are proposed templates, not existing repository gold scripts.

## Complete source listings

### reference.py

```python
"""reference: reusable reference template."""
import sys
from datetime import datetime

# CHANGE THESE VARIABLES
SCRIPT_NAME = "Reference script"

def main():
    print(SCRIPT_NAME)
    # INSERT YOUR CODE HERE
    pass
    # END USER IMPLEMENTATION

if __name__ == "__main__":
    try:
        print(f"START {datetime.now().isoformat()}")
        main()
        print("COMPLETE")
        sys.exit(0)
    except Exception as error:
        print(f"ERROR: {error}", file=sys.stderr)
        sys.exit(1)
```

### reference.ps1

```powershell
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
```

### file_read.py

```python
"""file_read: reusable reference template."""
import sys
from datetime import datetime

from pathlib import Path

def main():
    # CHANGE THIS PATH
    path = Path("sample.txt")
    for line in path.read_text(encoding="utf-8").splitlines():
        # INSERT YOUR CODE HERE
        print(line)

if __name__ == "__main__":
    try:
        print(f"START {datetime.now().isoformat()}")
        main()
        print("COMPLETE")
        sys.exit(0)
    except Exception as error:
        print(f"ERROR: {error}", file=sys.stderr)
        sys.exit(1)
```

### file_read.ps1

```powershell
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
```

### file_write.py

```python
"""file_write: reusable reference template."""
import sys
from datetime import datetime

from pathlib import Path

def main():
    # CHANGE THESE VARIABLES
    path = Path("output.txt")
    content = "INSERT YOUR TEXT HERE"
    with path.open("x", encoding="utf-8") as handle:
        handle.write(content + "\n")

if __name__ == "__main__":
    try:
        print(f"START {datetime.now().isoformat()}")
        main()
        print("COMPLETE")
        sys.exit(0)
    except Exception as error:
        print(f"ERROR: {error}", file=sys.stderr)
        sys.exit(1)
```

### file_write.ps1

```powershell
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
```

### loop.py

```python
"""loop: reusable reference template."""
import sys
from datetime import datetime

def main():
    # CHANGE THIS LIST
    items = ["alpha", "beta", "gamma"]
    for item in items:
        # INSERT YOUR CODE HERE
        print(item)

if __name__ == "__main__":
    try:
        print(f"START {datetime.now().isoformat()}")
        main()
        print("COMPLETE")
        sys.exit(0)
    except Exception as error:
        print(f"ERROR: {error}", file=sys.stderr)
        sys.exit(1)
```

### loop.ps1

```powershell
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
```

### function.py

```python
"""function: reusable reference template."""
import sys
from datetime import datetime

def process(value):
    # INSERT YOUR FUNCTION LOGIC HERE
    return value.upper()

def main():
    print(process("sample"))

if __name__ == "__main__":
    try:
        print(f"START {datetime.now().isoformat()}")
        main()
        print("COMPLETE")
        sys.exit(0)
    except Exception as error:
        print(f"ERROR: {error}", file=sys.stderr)
        sys.exit(1)
```

### function.ps1

```powershell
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
```

### json_read.py

```python
"""json_read: reusable reference template."""
import sys
from datetime import datetime

import json
from pathlib import Path

def main():
    # CHANGE THIS PATH
    data = json.loads(Path("sample.json").read_text(encoding="utf-8"))
    # INSERT YOUR CODE HERE
    print(json.dumps(data, indent=2))

if __name__ == "__main__":
    try:
        print(f"START {datetime.now().isoformat()}")
        main()
        print("COMPLETE")
        sys.exit(0)
    except Exception as error:
        print(f"ERROR: {error}", file=sys.stderr)
        sys.exit(1)
```

### json_read.ps1

```powershell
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
```

### logging.py

```python
"""logging: reusable reference template."""
import sys
from datetime import datetime

import logging

def main():
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    logging.info("Starting")
    # INSERT YOUR CODE HERE
    logging.info("Finished")

if __name__ == "__main__":
    try:
        print(f"START {datetime.now().isoformat()}")
        main()
        print("COMPLETE")
        sys.exit(0)
    except Exception as error:
        print(f"ERROR: {error}", file=sys.stderr)
        sys.exit(1)
```

### logging.ps1

```powershell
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
```

### arguments.py

```python
"""arguments: reusable reference template."""
import sys
from datetime import datetime

import argparse

def main():
    parser = argparse.ArgumentParser()
    # CHANGE OR ADD ARGUMENTS HERE
    parser.add_argument("--name", default="sample")
    args = parser.parse_args()
    # INSERT YOUR CODE HERE
    print(args.name)

if __name__ == "__main__":
    try:
        print(f"START {datetime.now().isoformat()}")
        main()
        print("COMPLETE")
        sys.exit(0)
    except Exception as error:
        print(f"ERROR: {error}", file=sys.stderr)
        sys.exit(1)
```

### arguments.ps1

```powershell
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
```

### path_check.py

```python
"""path_check: reusable reference template."""
import sys
from datetime import datetime

from pathlib import Path

def main():
    # CHANGE THIS PATH
    path = Path("sample.txt")
    if not path.is_file():
        raise FileNotFoundError(path)
    # INSERT YOUR CODE HERE
    print(path.resolve())

if __name__ == "__main__":
    try:
        print(f"START {datetime.now().isoformat()}")
        main()
        print("COMPLETE")
        sys.exit(0)
    except Exception as error:
        print(f"ERROR: {error}", file=sys.stderr)
        sys.exit(1)
```

### path_check.ps1

```powershell
# path_check: reusable reference template
$ErrorActionPreference = "Stop"
try {
    Write-Host "START $(Get-Date -Format o)"
    # CHANGE THIS PATH
    $Path = 'sample.txt'
    if (-not (Test-Path -LiteralPath $Path -PathType Leaf)) {
        throw "File not found: $Path"
    }
    # INSERT YOUR CODE HERE
    Resolve-Path -LiteralPath $Path
    Write-Host "COMPLETE"
    exit 0
}
catch {
    [Console]::Error.WriteLine($_.ToString())
    exit 1
}
```