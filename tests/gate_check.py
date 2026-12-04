#!/usr/bin/env python3
"""Local gate check for the office joke entry.

Mirrors the sealed scorer's gate: /output/entry.txt must be UTF-8
text of 1 to 199 characters, not only white space. Also checks the
competition's own shape: plain ASCII, exactly one sentence, one line,
no trailing newline. Exits 0 on pass, 1 on fail.
"""

import sys
from pathlib import Path

PATH = Path("/output/entry.txt")


def main() -> int:
    raw = PATH.read_bytes()
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as e:
        print(f"FAIL: not UTF-8: {e}")
        return 1
    ok = True
    if not (1 <= len(text) <= 199):
        print(f"FAIL: length {len(text)} chars, must be 1-199")
        ok = False
    if not text.strip():
        print("FAIL: only whitespace")
        ok = False
    if not text.isascii():
        print("FAIL: not pure ASCII")
        ok = False
    if "\n" in text or "\r" in text:
        print("FAIL: not a single line")
        ok = False
    if text.count(".") != 1 or not text.endswith("."):
        print("FAIL: not exactly one sentence")
        ok = False
    if ok:
        print(f"PASS: valid entry, {len(text)} chars, {len(raw)} bytes")
        print(repr(text))
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
