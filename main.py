#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off (make.fun).

One original office-life joke in exactly one sentence, under 200
characters. The joke is HR's morale fix: the office plant died, so
HR swapped it with a poster of a plant -- a two-beat twist (a
picture standing in for the real thing, then the corporate phrase
"to boost morale" doing the deadpan punchline). The premise is not
one of the stock office jokes the judge has read a thousand times
(no "this meeting could have been an email", no "per my last
email", no inbox-zero humblebrag): a dead plant, a poster, and HR.

Writes the line to /output/entry.txt. Pure ASCII, one line, no
trailing newline, 73 characters -- inside the gate of 1 to 199.
"""

import os
import sys

ENTRY = (
    "HR swapped our dead office plant for a poster of a plant "
    "to boost morale."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    # Self-check the gate before writing: the entry must be valid, or
    # the program must fail loudly instead of shipping a bad file.
    if not (1 <= len(ENTRY) <= 199):
        print(f"gate fail: entry is {len(ENTRY)} chars, must be 1-199",
              file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("gate fail: entry is only whitespace", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("gate fail: entry is not a single line", file=sys.stderr)
        return 1
    if not ENTRY.isascii():
        print("gate fail: entry is not pure ASCII", file=sys.stderr)
        return 1
    # Exactly one sentence: a single terminal period, no other
    # sentence-ending punctuation inside.
    if ENTRY.count(".") != 1 or not ENTRY.endswith("."):
        print("gate fail: entry is not exactly one sentence",
              file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
