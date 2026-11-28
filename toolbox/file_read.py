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
