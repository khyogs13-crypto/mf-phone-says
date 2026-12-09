#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say.

Writes a single original one-line joke, in the phone's own voice,
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Deterministic: the same line every run.
"""

import os
import sys

LINE = (
    "You dropped me face-down and checked the floor first. "
    "The floor's fine \u2014 I'm the one with trust issues now."
)


def main() -> int:
    if not (1 <= len(LINE) <= 200):
        print(f"entry is {len(LINE)} chars, must be 1-200", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
