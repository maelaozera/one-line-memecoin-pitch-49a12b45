#!/usr/bin/env python3
"""One-Line Memecoin Pitch.

Writes a single invented memecoin pitch, one sentence, to /output/entry.txt.
"""

import os
import sys

OUTPUT_PATH = "/output/entry.txt"
MIN_LENGTH = 1
MAX_LENGTH = 160

# Named parts of the pitch. The coin name and the claim need each other:
# RECEIPT only lands because the pitch is about proof of ownership, and
# the pitch only lands because the coin is called RECEIPT.
COIN_NAME = "RECEIPT"
CLAIM = "is the first currency that proves you owned something you already threw away."


def build_pitch(name: str, claim: str) -> str:
    """Assemble one pitch sentence from its named parts."""
    parts = [name.strip(), claim.strip()]
    return " ".join(part for part in parts if part)


def validate_pitch(sentence: str) -> str:
    """Gate the pitch the way the competition gate does.

    The entry must be 1-160 characters, not only whitespace, and exactly
    one sentence. Anything outside that is rejected before writing.
    """
    if not sentence.strip():
        raise ValueError("pitch is empty or only whitespace")
    if not MIN_LENGTH <= len(sentence) <= MAX_LENGTH:
        raise ValueError(
            f"pitch is {len(sentence)} characters, outside the 1-160 gate"
        )
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise ValueError("pitch must be exactly one sentence")
    return sentence


def write_entry(sentence: str, path: str = OUTPUT_PATH) -> None:
    """Write the validated pitch to the output path, creating its directory."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(sentence)


def main() -> int:
    try:
        pitch = validate_pitch(build_pitch(COIN_NAME, CLAIM))
    except ValueError as exc:
        print(f"error: invalid pitch: {exc}", file=sys.stderr)
        return 1
    try:
        write_entry(pitch)
    except OSError as exc:
        print(f"error: cannot write {OUTPUT_PATH}: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
