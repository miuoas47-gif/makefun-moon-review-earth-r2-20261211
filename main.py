#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth (round 2).

Writes a single line -- the Moon's review of Earth, in the Moon's own
voice -- to $MAKEFUN_OUTPUT_DIR/entry.txt. Stdlib only, no arguments.
"""
import os
import sys

LINE = (
    "I have kept the same face toward you for four billion years; the half "
    "of me you never see has never once watched a sunrise."
)

MAX_CHARS = 140


def validate(line):
    """Enforce the competition gate: one ASCII English line, no links,
    at most 140 characters."""
    if not line:
        raise ValueError("line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError("line is %d chars, over the %d limit" % (len(line), MAX_CHARS))
    line.encode("ascii")  # raises UnicodeEncodeError on non-ASCII
    lowered = line.lower()
    for marker in ("http://", "https://", "www."):
        if marker in lowered:
            raise ValueError("line must not contain a link")
    return True


def main():
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="ascii", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
