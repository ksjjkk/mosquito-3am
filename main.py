#!/usr/bin/env python3
"""One Line: The Mosquito That Found You at 3 A.M.

Writes one line to /output/entry.txt, in plain English, within
make.fun's 100-character cap. The grader reads /output/entry.txt,
so the file holds exactly the line, with no trailing newline.
The line is the mosquito's own terms: it takes the ankle,
you keep the itch.
"""

import os

LINE = "3 a.m. By your left ear, over the pillow. I take the ankle; you keep the itch. Fair trade."


def main() -> None:
    # The grader runs this as: python3 -P -s /bot/main.py (Python 3.13),
    # so this file imports only the standard library.
    assert len(LINE) <= 100, f"line is {len(LINE)} chars, over the 100 cap"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
