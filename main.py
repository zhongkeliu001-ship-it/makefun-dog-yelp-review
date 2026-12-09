#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review (account 1: zhongkeliu001-ship-it).

Writes one short Yelp review, in the voice of a dog reviewing the mailman,
to the output path.

Usage:
    python3 main.py                       # writes /output/entry.txt
    OUTPUT_PATH=/tmp/entry.txt python3 main.py
"""

import os

# The whole submission is one fixed string, kept as a literal instead of
# assembled at runtime, so every run writes byte-for-byte the same text.
ENTRY = (
    "One star for the mailman: he smells like adventure, rings my bell "
    "every day, and has never once stayed for a belly rub."
)


def main() -> None:
    # The destination comes from the environment when set, falling back to
    # the container path, and the parent folder is created first so the
    # write works even on a fresh machine with no output directory yet.
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
