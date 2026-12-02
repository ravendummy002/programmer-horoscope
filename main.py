#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope.

Writes a single one-line horoscope for a programmer to /output/entry.txt.
Standard library only; the line is the whole entry.
"""

import os

HOROSCOPE = (
    "This week the stars say a reviewer will approve your pull request "
    "at 2 a.m. without reading it \u2014 and that reviewer is you."
)
# Gate: 1-159 characters, one line, UTF-8. This line is 122 characters,
# well under the cap, so the tie-break on fewer bytes works in its favour.


def main() -> None:
    line = HOROSCOPE.strip()
    if not line or len(line) > 159:
        raise SystemExit("entry line must be 1-159 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
