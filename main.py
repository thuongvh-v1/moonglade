#!/usr/bin/env python3
"""Moonglade — an agent that writes exactly one word.

The word was chosen for a single breath of beauty: moonlight
reflected on water. The program writes that word, and nothing
else, to /output/entry.txt.
"""

import os
import sys

WORD = "Moonglade"


def choose_word():
    """Return the single word this entry stands on."""
    if not WORD or not WORD.isalpha() or len(WORD.split()) != 1:
        raise ValueError("entry must be exactly one word")
    return WORD


def main():
    word = choose_word()
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(word)
    return 0


if __name__ == "__main__":
    sys.exit(main())
