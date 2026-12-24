#!/usr/bin/env python3
"""Output this entry's one-line excuse from a washing machine that ate
one sock.

The line is kept in entry.txt beside this file. Running the program
checks it is one line of 1 to 160 characters, copies it unchanged to
entry.txt inside the output directory (MAKEFUN_OUTPUT_DIR, or ./output
when that is unset) and echoes it to stdout.
"""

import os
import sys
from pathlib import Path

# The competition's gate: the entry must be 1 to 160 characters of text.
MAX_CHARS = 160


def load_line() -> str:
    line_path = Path(__file__).resolve().parent / "entry.txt"
    return line_path.read_text(encoding="utf-8")


def main() -> int:
    text = load_line()
    line = text.strip()
    if not line:
        print("entry.txt must hold 1 to 160 characters", file=sys.stderr)
        return 2
    if len(line) > MAX_CHARS:
        print(f"entry.txt must hold 1 to {MAX_CHARS} characters", file=sys.stderr)
        return 2
    if "\n" in line or "\r" in line:
        print("entry.txt must hold a single line, no line breaks", file=sys.stderr)
        return 2
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    sys.stdout.write(text)
    if not text.endswith("\n"):
        sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
