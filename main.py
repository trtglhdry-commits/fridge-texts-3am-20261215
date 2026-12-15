#!/usr/bin/env python3
"""The Fridge Texts at 3AM.

One line, sent by the fridge itself: the owner whispered "one bite"
27 minutes ago, and both witnesses -- the cake and the fridge --
are politely pretending this is normal. Dry, needy, observant,
and stamped 3:14 a.m. so there is no doubt who is texting, or when.

Writes the line to /output/entry.txt (UTF-8, well under the
160-character gate).
"""

import os
import sys

LINE = (
    "3:14 a.m. You whispered 'one bite' 27 minutes ago \u2014 "
    "the cake and I are both pretending this is normal."
)


def target_path():
    if len(sys.argv) > 1:
        return sys.argv[1]
    try:
        os.makedirs("/output", exist_ok=True)
        return "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        return os.path.join("output", "entry.txt")


def main():
    assert 1 <= len(LINE) <= 160, len(LINE)
    path = target_path()
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"wrote {path}: {len(LINE)} chars")


if __name__ == "__main__":
    main()
