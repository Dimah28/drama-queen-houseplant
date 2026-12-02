#!/usr/bin/env python3
"""Drama Queen Houseplant — make.fun bounty entry.

Writes one dramatic, funny single line in the voice of a neglected
houseplant to $MAKEFUN_OUTPUT_DIR/entry.txt: the plant accuses its
owner of watering the plastic fern instead of it, and files for
divorce — taking the sunlight. The line is 106 characters, 19 words:
inside the gate of 1-140 characters and at most 20 words.

Standard library only; no network access; writes only to
MAKEFUN_OUTPUT_DIR. Deterministic: the text is a constant, so two runs
write byte-identical files.
"""

import os
import sys

ENTRY = "You watered the plastic fern twice this week and me never. I'm filing for divorce and taking the sunlight."


def validate_entry(text: str) -> None:
    """Fail loudly if the line breaks the bounty gate (one line, 1-140
    characters, at most 20 words, no newline) instead of submitting a
    bad entry."""
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry is {len(text)} characters, must be 1-140")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    words = text.split()
    if len(words) > 20:
        raise ValueError(f"entry is {len(words)} words, must be at most 20")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")


def main() -> int:
    validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
