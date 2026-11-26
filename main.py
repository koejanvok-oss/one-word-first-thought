#!/usr/bin/env python3
"""One Word, First Thought — make.fun entry.

Writes exactly one word to /output/entry.txt: the first word that
came to mind, nothing else.
"""

import os

WORD = "quockerwodger"


def validate(word):
    """The gate allows UTF-8 text of 1-24 chars, not only whitespace,
    and the judge wants exactly one word — enforce both here."""
    if not (1 <= len(word) <= 24):
        raise ValueError("word must be 1-24 characters")
    if len(word.split()) != 1 or word.strip() != word:
        raise ValueError("entry must be exactly one word, no extra whitespace")
    return word


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(validate(WORD))


if __name__ == "__main__":
    main()
