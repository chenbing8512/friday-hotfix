#!/usr/bin/env python3
"""Friday 5 PM Hotfix: the sharpest one-line commit message - make.fun entry.

The program writes exactly one git commit line for a Friday 5 PM
production hotfix to /output/entry.txt: it names what broke and that
it is fixed, in as few hard words as possible, under 100 characters.
The line is a constant in this file: no input is read, no network is
used, and every run writes the same text, byte for byte.

The commit: prod forgot how to log in; taught it again before the
weekend noticed.
"""

import os

TEXT = "hotfix: prod forgot how to log in; taught it again before the weekend noticed"


def main():
    # Gate: one line, 1-100 characters.
    assert 1 <= len(TEXT) <= 100, "line must be 1-100 characters"
    assert "\n" not in TEXT, "line must be a single line"
    assert TEXT.startswith("hotfix: "), "line must read as a commit subject"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
