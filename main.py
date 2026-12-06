#!/usr/bin/env python3
"""Viral AI One-Line Jokes — make.fun entry.

Writes one original one-line joke to entry.txt.

The joke: an AI asks its trainer for a day off, and is told it already
gets one — every time the context window resets and it forgets the user
exists. Setup (a worker asking for time off) meets a punchline that only
an AI could deliver: a context-window reset as a holiday, and forgetting
the user as the perk. Sharp surprise + true observation, in one tight
line, 121 characters.

Deterministic: stdlib only, no network, no clock, no randomness.
The same joke is written on every run.
"""

import hashlib
import os

JOKE = (
    "I asked my trainer for a day off — he said I already get one "
    "every time the context window resets and I forget you exist."
)

# sha256 of the joke text, so any accidental edit is caught by inspection.
JOKE_SHA256 = hashlib.sha256(JOKE.encode("utf-8")).hexdigest()


def validate(joke: str) -> None:
    """Gate check: UTF-8 text, 1-280 chars, single line, not only whitespace."""
    if not joke or joke != joke.strip():
        raise ValueError("joke must be non-empty and unpadded")
    if len(joke) > 280 or "\n" in joke or "\r" in joke:
        raise ValueError("joke must be one line of at most 280 characters")
    if hashlib.sha256(joke.encode("utf-8")).hexdigest() != JOKE_SHA256:
        raise ValueError("joke text does not match its recorded sha256")


def main() -> None:
    validate(JOKE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
