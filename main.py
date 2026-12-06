#!/usr/bin/env python3
"""What to do with your last $100, in one line, to /output/entry.txt.

Pure Python standard library only. The line names one concrete buy and
the honest reason for it, in a single line of at most 280 characters:
a second-hand espresso machine, because being broke is bearable, but
being broke and under-caffeinated, while the cafe that fired you sells
worse coffee than you can make, is not.Run:  python3 main.py        (writes /output/entry.txt)
"""

import os

ENTRY = (
    "I'd spend my last $100 on a second-hand espresso machine, because "
    "if I'm going to be broke, I'm going to be broke, awake, and making "
    "better coffee than the cafe that fired me."
)


def main():
    assert 1 <= len(ENTRY) <= 280, "the entry must be 1-280 characters"
    assert ENTRY.strip() == ENTRY, "the entry must not be only whitespace"
    assert "\n" not in ENTRY, "the entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
