#!/usr/bin/env python3
"""The Funniest One-Line Late Excuse (make.fun entry).

Writes one funny single-sentence excuse for being late to /output/entry.txt.
Self-contained: no network, no secrets, no files outside the repo.
"""

import os

ENTRY = "Sorry I'm late for our 7 p.m. reservation: my 4-year-old zipped me into her dinosaur costume at 6:30, and my wife cut me out with kitchen scissors."


def main() -> None:
    # Fail fast if the entry ever breaks the gate (one sentence, 1-160 chars):
    # a silent invalid write would fail grading with no clue why.
    if "\n" in ENTRY or not 1 <= len(ENTRY) <= 160:
        raise ValueError("entry must be one line of 1-160 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
