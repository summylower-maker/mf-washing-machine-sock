#!/usr/bin/env python3
"""Run the washing machine's excuse out to the entry file.

The excuse itself lives in entry.txt next to this script. This program
reads it, makes sure it is a single line between 1 and 160 characters
long, and drops an unchanged copy into the output folder the harness
reads (MAKEFUN_OUTPUT_DIR, falling back to ./output). It also prints
the line, so a human running it by hand can see what got submitted.
"""

import os
import sys
from pathlib import Path

LIMIT = 160
SOURCE = Path(__file__).resolve().parent / "entry.txt"


def read_excuse() -> str:
    return SOURCE.read_text(encoding="utf-8")


def complain(message: str) -> int:
    print(f"entry.txt: {message}", file=sys.stderr)
    return 2


def check(text: str) -> int | None:
    line = text.strip()
    if not line:
        return complain("the excuse is empty")
    if len(line) > LIMIT:
        return complain(f"the excuse is {len(line)} characters, over the {LIMIT} limit")
    if "\n" in line or "\r" in line:
        return complain("the excuse must be one line, with no line breaks")
    if line.startswith('"') and line.endswith('"'):
        return complain("the excuse must not be wrapped in quotation marks")
    return None


def run() -> int:
    text = read_excuse()
    failed = check(text)
    if failed is not None:
        return failed
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "output")
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(text, encoding="utf-8")
    sys.stdout.write(text)
    if not text.endswith("\n"):
        sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
