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
