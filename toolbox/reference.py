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
