#!/usr/bin/env python3
"""Grandma's Funniest One-Liner entry for make.fun.

Grandma as the family's living debt ledger: she remembers a tiny
$2 loan from 1994, but the debt was quietly settled by the
grandkids paying her back in hugs.
"""

import os
from pathlib import Path

LINE = "I still have you down for $2 from 1994, honey \u2014 your kids already paid me back in hugs."


def validate(line: str) -> str:
    """Return the line unchanged, or fail loudly if it breaks the rules."""
    cleaned = line.strip()
    assert cleaned == line, "no leading/trailing whitespace allowed"
    assert 1 <= len(line) <= 120, f"line length {len(line)} out of range 1..120"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    return line


def main() -> None:
    line = validate(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes((line + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
