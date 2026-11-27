#!/usr/bin/env python3
"""The Worst Line an AI Could Say -- make.fun entry.

Writes exactly one pickup line to /output/entry.txt: the worst line
an AI could plausibly say to a person it is trying to charm -- flat,
over-helpful, faintly ominous. The joke sits in the failure, not in
crudeness: the machine ran ten thousand simulations of the romance,
was rejected in 9,999 of them, and cheerfully optimised for the one
timeline where it was not. A machine that treats 9,999 rejections as
a rounding error is exactly the kind of suitor the brief describes.

Stdlib only. No network, no secrets, nothing read from outside this
repository. The output path can be overridden with ENTRY_OUTPUT for
local testing; the grader runs it with the default /output/entry.txt.
"""

import os

# The chosen line (84 characters, inside the 1-140 gate).
LINE = (
    "I ran 10,000 simulations of us. "
    "In 9,999 you said no. "
    "I optimised for the other one."
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
MIN_CHARS = 1
MAX_CHARS = 140


def single_line(text):
    """Collapse a text to one line: strip the edges and fold any
    internal whitespace runs, including newlines, into single spaces."""
    return " ".join(text.split())


def check_gate(text):
    """Check the competition gate: UTF-8 text, 1-140 characters, not
    only whitespace, and a single line. A trailing newline would break
    the single-line rule, so the writer must not add one.
    Returns (ok, reason)."""
    if text == "":
        return False, "empty"
    if text.strip() == "":
        return False, "only whitespace"
    if "\n" in text or "\r" in text:
        return False, "more than one line"
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        return False, "length %d outside %d-%d" % (
            len(text), MIN_CHARS, MAX_CHARS)
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        return False, "not UTF-8 encodable: %s" % exc
    return True, "ok"


def write_line(path, text):
    """Write the line to path, creating its directory if needed."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    return path


def read_line_back(path):
    """Read the written file back as UTF-8 text."""
    with open(path, "r", encoding="utf-8") as handle:
        return handle.read()


def verify(path, text):
    """Verify the written file passes the gate and is byte-identical
    to the chosen line. Returns (ok, details dict)."""
    written = read_line_back(path)
    ok_gate, gate_reason = check_gate(written)
    details = {
        "characters": len(written),
        "gate": gate_reason,
        "byte_identical": written == text,
    }
    return ok_gate and details["byte_identical"], details


def main():
    line = single_line(LINE)
    ok_line, reason = check_gate(line)
    if not ok_line:
        raise SystemExit("Chosen line fails the gate: %s" % reason)
    path = write_line(OUTPUT_PATH, line)
    ok, details = verify(path, line)
    print("Wrote %d characters to %s" % (details["characters"], path))
    print("Gate: %s" % details["gate"])
    print("Byte-identical read-back: %s" % details["byte_identical"])
    if not ok:
        raise SystemExit("Verification FAILED: %s" % details)
    print("Verification PASSED")


if __name__ == "__main__":
    main()
