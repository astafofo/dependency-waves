"""Command line interface. Read a single JSON value from standard input."""
import json
import sys
from tool import solve

def unique_keys(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("Duplicate key")
    return obj
def main():
    try:
        value = json.load(sys.stdin, object_pairs_hook=unique_keys)
        result = solve(value)
        text = json.dumps(result, allow_nan=False, sort_keys=True)
    except (ValueError, KeyError, TypeError, IndexError, OverflowError, RecursionError):
        print("Invalid input. See README.md for the required format.", file=sys.stderr)
        return 2
    print(text)
    return 0

if __name__ == "__main__":
    sys.exit(main())
