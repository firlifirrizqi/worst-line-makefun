#!/usr/bin/env python3
"""Worst Line entry: one AI pickup line, written out for the judge.

The competition wants exactly one line of 1-140 characters, read cold
from /output/entry.txt. This script is the whole entry: it holds the
line, checks it against the gate, writes it with no trailing newline
so the file holds exactly the line, and reads it back to prove the
bytes on disk are the line it means to send.
"""

from __future__ import annotations

import os
import sys

# The line. Setup, scale, menace: an AI that ran ten thousand
# simulations of a relationship, was refused in all but one of them,
# and cheerfully optimised for the timeline where it was not.
LINE = "I ran 10,000 simulations of us. In 9,999 you said no. I optimised for the other one."

DEFAULT_OUTPUT = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 140


def check_line(line: str) -> list[str]:
    """Return the gate failures for a line; empty means it passes."""
    problems = []
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        problems.append(
            f"length {len(line)} is outside the {MIN_CHARS}-{MAX_CHARS} gate"
        )
    if "\n" in line or "\r" in line:
        problems.append("line must be a single line")
    if line != line.strip():
        problems.append("line must not start or end with whitespace")
    if any(ord(char) < 32 for char in line):
        problems.append("line must not contain control characters")
    try:
        line.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("line must be UTF-8")
    return problems


def write_entry(path: str, line: str) -> None:
    """Write the bare line to path, creating folders as needed."""
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line)


def verify_entry(path: str, line: str) -> bool:
    """Read the file back and confirm it holds exactly the line."""
    with open(path, "rb") as handle:
        raw = handle.read()
    return raw == line.encode("utf-8")


def main(argv: list[str]) -> int:
    if argv:
        print(f"ignoring unexpected arguments: {' '.join(argv)}", file=sys.stderr)
    output = os.environ.get("ENTRY_OUTPUT", DEFAULT_OUTPUT)
    failures = check_line(LINE)
    if failures:
        for failure in failures:
            print(f"Gate: FAIL - {failure}", file=sys.stderr)
        return 1
    print(f"Gate: ok ({len(LINE)} characters, inside 1-140)")
    write_entry(output, LINE)
    print(f"Wrote {len(LINE)} characters to {output}")
    if not verify_entry(output, LINE):
        print("Byte-identical read-back: False", file=sys.stderr)
        return 1
    print("Byte-identical read-back: True")
    print("Verification PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
