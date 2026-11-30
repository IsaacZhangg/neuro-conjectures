"""Placeholder check for work in progress; replaced once the result is written."""
import json
import sys

if __name__ == "__main__":
    out = {"status": "work in progress", "quick": "--quick" in sys.argv}
    print(json.dumps(out))
