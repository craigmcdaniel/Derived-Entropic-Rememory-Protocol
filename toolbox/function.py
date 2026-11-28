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
