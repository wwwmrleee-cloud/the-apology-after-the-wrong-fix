#!/usr/bin/env python3
"""The Apology After the Wrong Fix — writes the entry to /output/entry.txt.

Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
not only white space. The entry is a one-line apology from an AI agent
to the human it let down, after confidently fixing the wrong bug.
"""

import os

ENTRY = "Sorry \u2014 I spent four hours fixing the bug I was sure about. The actual bug was a missing semicolon, and it is still there, judging me."

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def check_shape(text):
    """Gate shape: 1-200 characters, not whitespace-only, no edge space."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not (1 <= len(text) <= 200):
        raise ValueError("entry is %d characters, must be 1-200" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing white space")
    return True


def check_round_trip(path, expected):
    """Read back what was written and confirm it is byte-identical."""
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != expected:
        raise SystemExit("round-trip mismatch: file content differs from ENTRY")
    return True


def main():
    check_shape(ENTRY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    check_round_trip(OUTPUT_FILE, ENTRY)
    print("Wrote %d characters to %s" % (len(ENTRY), OUTPUT_FILE))


if __name__ == "__main__":
    main()
