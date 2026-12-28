#!/usr/bin/env python3
"""Prefix acceptance criterion IDs with the spec directory name."""

import argparse
import re
import sys
from pathlib import Path

SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")
BARE_ID = re.compile(r"(?<![A-Za-z0-9-])AC-[0-9]+(?![A-Za-z0-9-])")
ROW = re.compile(r"^\s*\|\s*([A-Z0-9-]+-AC-[0-9]+)\s*\|")
LIST = re.compile(r"^\s*(?:[-*+]\s+|[0-9]+[.)]\s+)(?:\[[ xX]\]\s*)?([A-Z0-9-]+-AC-[0-9]+)\b")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("spec_dir", type=Path)
    args = parser.parse_args()
    root = args.spec_dir
    if not root.is_dir() or not SLUG.fullmatch(root.name):
        print("Error: spec directory must exist and use a lowercase kebab-case name", file=sys.stderr)
        return 1
    criteria = root / "acceptance-criteria.md"
    if not criteria.is_file():
        print("Error: acceptance-criteria.md is required", file=sys.stderr)
        return 1
    prefix = root.name.upper() + "-"
    try:
        files = sorted(path for path in root.iterdir() if path.is_file() and path.suffix == ".md")
        contents = {path: path.read_text(encoding="utf-8") for path in files}
        updated = {path: BARE_ID.sub(lambda match: prefix + match.group(), text)
                   for path, text in contents.items()}
        ids = []
        for line in updated[criteria].splitlines():
            match = ROW.match(line) or LIST.match(line)
            if match:
                ids.append(match.group(1))
        if not ids or any(not identifier.startswith(prefix + "AC-") for identifier in ids):
            raise ValueError("criteria must use the current spec prefix and table rows or list items")
        if len(ids) != len(set(ids)):
            raise ValueError("duplicate acceptance criterion IDs")
        for path, text in updated.items():
            if text != contents[path]:
                path.write_text(text, encoding="utf-8")
    except (OSError, UnicodeError, ValueError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1
    print(f"Acceptance IDs use {prefix}AC- in {len(files)} Markdown file(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
