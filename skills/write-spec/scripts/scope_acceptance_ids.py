#!/usr/bin/env python3
"""Validate spec-scoped acceptance criterion IDs without changing files."""

import argparse
import re
import sys
from pathlib import Path

SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")
ID = re.compile(r"(?<![A-Za-z0-9-])(?:[A-Za-z0-9]+(?:-[A-Za-z0-9]+)*-)?AC-[0-9]+(?![A-Za-z0-9-])")
DEFINITION = re.compile(r"^\s*(?:\|\s*|#{1,6}\s+|[-*+]\s+|[0-9]+[.)]\s+)?(?:\[[ xX]\]\s*)?([A-Za-z0-9-]*AC-[0-9]+)(?=\s|\||:|$)")
GIVEN = re.compile(r"^\s*GIVEN\b", re.IGNORECASE)
THEN = re.compile(r"^\s*THEN\b", re.IGNORECASE)


def validate(root: Path) -> list[str]:
    if not root.is_dir() or not SLUG.fullmatch(root.name):
        return ["spec directory must exist and use a lowercase kebab-case name"]
    criteria = root / "acceptance-criteria.md"
    if not criteria.is_file():
        return ["acceptance-criteria.md is required"]
    prefix = root.name + "-AC-"
    files = sorted(path for path in root.iterdir() if path.is_file() and path.suffix == ".md")
    errors = []
    seen = set()
    active = False
    in_criteria_table = False
    try:
        for path in files:
            for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
                for match in ID.finditer(line):
                    if match.group().startswith("AC-"):
                        errors.append(f"{path.name}:{number}: unprefixed ID {match.group()}")
                if path != criteria:
                    continue
                cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
                if line.lstrip().startswith("|") and cells[0].lower() == "id":
                    in_criteria_table = True
                    continue
                if in_criteria_table and not line.lstrip().startswith("|"):
                    in_criteria_table = False
                if in_criteria_table and not re.fullmatch(r":?-+:?", cells[0]):
                    if not re.fullmatch(re.escape(prefix) + r"[0-9]+", cells[0]):
                        errors.append(f"{path.name}:{number}: table row needs a {prefix}<number> ID")
                match = DEFINITION.match(line)
                if match:
                    identifier = match.group(1)
                    if not identifier.startswith(prefix):
                        errors.append(f"{path.name}:{number}: expected {prefix}<number>, got {identifier}")
                    if identifier in seen:
                        errors.append(f"{path.name}:{number}: duplicate ID {identifier}")
                    seen.add(identifier)
                    active = True
                elif GIVEN.match(line) and not active:
                    errors.append(f"{path.name}:{number}: GIVEN has no criterion ID")
                if THEN.match(line):
                    active = False
        if not seen:
            errors.append("acceptance-criteria.md: no acceptance criterion IDs found")
    except (OSError, UnicodeError) as error:
        errors.append(str(error))
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("spec_dir", type=Path)
    errors = validate(parser.parse_args().spec_dir)
    if errors:
        for error in errors:
            print(f"Error: {error}", file=sys.stderr)
        return 1
    print("Acceptance criterion ID validation passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
