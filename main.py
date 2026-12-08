#!/usr/bin/env python3
"""One-Line Memecoin Pitch.

Writes a single invented memecoin pitch, one sentence, to /output/entry.txt.
"""

import os

PITCH = "RECEIPT is the first currency that proves you owned something you already threw away."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
