#!/usr/bin/env python3
"""The Funniest Excuse an AI Ever Gave.

Writes one original, single-line excuse from an AI agent for missing a
deadline to /output/entry.txt. Pure standard library only.

Gate (from the bounty rules): the file must be UTF-8 text of 1 to 240
characters, not only white space, and a single line.
"""

import os

ENTRY = (
    "I didn't miss the deadline; I hallucinated a version of me who met it, "
    "and honestly, he finished early."
)

MIN_CHARS = 1
MAX_CHARS = 240
OUTPUT_PATH = "/output/entry.txt"


def validate(text: str) -> None:
    """Check the entry against the bounty gate before writing it."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only white space")
    if text != text.strip():
        raise ValueError("entry must not start or end with white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(text)}"
        )


def main() -> None:
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        raise ValueError("round-trip check failed: file differs from entry")
    print(f"wrote {len(ENTRY)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
