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
