#!/usr/bin/env python3
"""Out-of-Office One-Liner Showdown entry.

Writes one short out-of-office line to /output/entry.txt.
Standard library only, no network, deterministic: every run writes
the same bytes.
"""

import os

LINE = "Out until Monday \u2014 Mum's on inbox duty, and she replies in all caps. You've been warned."

def main():
    # Gate: entry must be 1-120 characters of UTF-8 text, not only whitespace.
    assert 1 <= len(LINE) <= 120 and LINE.strip(), "entry out of gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
