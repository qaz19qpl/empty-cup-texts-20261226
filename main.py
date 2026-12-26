#!/usr/bin/env python3
"""Write one text message from an empty coffee mug at 3 PM."""

import os
import sys

MESSAGE = (
    "hey. mug here. empty since noon and now just a coaster with a handle. "
    "refill me by 3:05 or I'm telling the kettle you replaced me with water."
)
OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    # The bounty accepts exactly one line of 1-160 characters.
    if not 1 <= len(MESSAGE) <= 160 or "\n" in MESSAGE or "\r" in MESSAGE:
        return 1
    parent = os.path.dirname(OUTPUT_PATH)
    os.makedirs(parent, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(MESSAGE)
    try:
        os.chmod(OUTPUT_PATH, 0o644)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
