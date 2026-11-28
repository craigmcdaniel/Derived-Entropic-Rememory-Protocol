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
