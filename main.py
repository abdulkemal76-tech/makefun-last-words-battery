#!/usr/bin/env python3
"""Last Words at One Percent — make.fun entry.

Writes the single dying line of a phone battery at 1% to
/output/entry.txt. One line, nothing else.
"""

import os

LINE = "23:47. Tell Mum I loved her. Tell the charger I never did."


def main() -> None:
    # The sealed gate accepts UTF-8 text of 1 to 200 characters, not only
    # whitespace, and the judge reads exactly one line: refuse to write
    # anything that would fail either rule instead of shipping it.
    text = LINE.strip()
    if not text or "\n" in text or len(text) > 200:
        raise ValueError("entry line must be one non-empty line of <= 200 chars")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
