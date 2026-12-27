#!/usr/bin/env python3
"""Check the line limit for Markdown files in one spec directory."""

import argparse
import sys
from pathlib import Path

MAX_LINES = 100


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("spec_dir", type=Path, help="Path to the named spec directory")
    args = parser.parse_args()

    if not args.spec_dir.is_dir():
        print(f"Error: spec directory does not exist: {args.spec_dir}", file=sys.stderr)
        return 1

    try:
        files = sorted(
            path for path in args.spec_dir.iterdir()
            if path.is_file() and path.suffix.lower() == ".md"
        )
        if not files:
            print(f"Error: no Markdown files found in {args.spec_dir}", file=sys.stderr)
            return 1

        failures = []
        for path in files:
            with path.open(encoding="utf-8") as file:
                count = sum(1 for _ in file)
            if count > MAX_LINES:
                failures.append((path, count))
    except (OSError, UnicodeError) as error:
        print(f"Error reading spec files: {error}", file=sys.stderr)
        return 1

    if failures:
        for path, count in failures:
            print(f"{path}: {count} lines (maximum {MAX_LINES})", file=sys.stderr)
        return 1

    print(f"Line limit passed: {len(files)} Markdown file(s), maximum {MAX_LINES} lines each.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
