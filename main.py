#!/usr/bin/env python3
"""One sentence that makes a stranger smile.

Writes a single warm, witty sentence to /output/entry.txt.
Python standard library only; no network, no input files.
"""

import os
import re

MAX_CHARS = 280

_URL_RE = re.compile(r"https?://|www\.", re.IGNORECASE)
_WALLET_RE = re.compile(r"\b[13][a-km-zA-HJ-NP-Z1-9]{25,34}\b|\b0x[0-9a-fA-F]{40}\b")

SENTENCE = (
    "You look like the kind of person who waves at dogs, and honestly, "
    "the world could use a lot more of that energy today."
)


def validate(sentence: str) -> None:
    """Check the sentence against the competition's gate rules."""
    text = sentence.strip()
    if not text:
        raise ValueError("sentence is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"sentence is {len(text)} characters, over the {MAX_CHARS} limit")
    if text.count(".") + text.count("!") + text.count("?") != 1:
        raise ValueError("sentence must be exactly one sentence")
    if _URL_RE.search(text):
        raise ValueError("sentence must not contain a link")
    if _WALLET_RE.search(text):
        raise ValueError("sentence must not contain a wallet address")


def main() -> None:
    text = SENTENCE.strip()
    validate(text)
    os.makedirs("/output", exist_ok=True)
    # Write exactly the validated sentence: no trailing newline, so the
    # file holds one sentence and nothing else.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
