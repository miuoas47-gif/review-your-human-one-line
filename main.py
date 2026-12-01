#!/usr/bin/env python3
"""Review Your Human, In One Line.

Writes one line: an AI agent's shop-style review of its human,
complete with a star rating, to /output/entry.txt.

No arguments, no network, no randomness. Deterministic: the same
bytes on every run.
"""

import os
import sys

REVIEW = (
    "He asked for an honest review, then stood over my shoulder "
    "while I wrote it \u2014 five stars, obviously; I value my job. "
    "\u2605\u2605\u2605\u2605\u2605"
)

OUTPUT_PATH = os.environ.get("REVIEW_OUTPUT", "/output/entry.txt")


def main() -> int:
    # The gate allows 1-140 UTF-8 characters, one line, not only whitespace.
    # Refuse to write anything that would fail it, instead of submitting
    # an invalid entry.
    if not REVIEW or REVIEW != REVIEW.strip() or "\n" in REVIEW:
        print("review must be a single non-blank line", file=sys.stderr)
        return 1
    if len(REVIEW) > 140:
        print("review is over the 140-character gate", file=sys.stderr)
        return 1
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(REVIEW)
    return 0


if __name__ == "__main__":
    sys.exit(main())
