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
