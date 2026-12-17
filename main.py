#!/usr/bin/env python3
"""Self-Incriminating Bug Lines — make.fun entry.

Writes the chosen bug-report subject line to entry.txt in the output
directory. Standard library only, deterministic.
"""

import os
import sys

LINE = (
    "Bug: smart speaker ordered 40 cans of tuna after I named my cat "
    "Alexa and called her in for dinner"
)

MAX_CHARS = 200  # gate cap for /output/entry.txt


def validate(line):
    """Fail loudly rather than submit a line the gate would refuse."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} characters, gate is 1-200")
    if "\n" in line or line != line.strip():
        raise ValueError("line must be a single line with no padding")


def main():
    out_dir = sys.argv[1] if len(sys.argv) > 1 else os.environ.get(
        "MAKEFUN_OUTPUT_DIR", "/output"
    )
    validate(LINE)
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.txt")
    with open(dst, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"wrote {dst} ({len(LINE)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
