#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans.

Writes one single-line warning label — the kind that should come printed
on the box of a human being — to /output/entry.txt, deterministically.
"""

import os

LABEL = (
    "WARNING: Says 'I'm five minutes away' while still in bed, then "
    "completes its entire morning routine in four panicked minutes."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_WORDS = 25
MAX_CHARS = 180


def main() -> None:
    text = LABEL
    words = text.split()
    if "\n" in text or "\r" in text:
        raise ValueError("label must be a single line")
    if not text.strip():
        raise ValueError("label must not be only whitespace")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"label must be 1-{MAX_CHARS} chars, got {len(text)}")
    if len(words) > MAX_WORDS:
        raise ValueError(f"label must be at most {MAX_WORDS} words, got {len(words)}")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
