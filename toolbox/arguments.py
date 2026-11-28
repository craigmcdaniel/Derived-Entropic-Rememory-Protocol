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
