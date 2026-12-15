#!/usr/bin/env python3
"""Both Gave Directions — entry for "One Line: The Funniest Reason You Are Running Late Today".

Why this line works:
- "18 minutes" against "41" does the arithmetic of being late:
  the trip was shorter than the phone call about the trip, so no
  further explanation is needed once those numbers collide.
- GPS and Mom are two authorities giving directions, only one of
  which knows the destination — everyone has lived the version
  where a parent narrates a route they are not on.
- "both gave directions" closes on the parallel: competence and
  confidence turn out to be unrelated, and the speaker, stuck
  between them, obeyed both. That is the reversal, saved for last.
"""

import os
import sys

ENTRY = (
    "GPS said 18 minutes, Mom called for 41 — only one knew "
    "where I was going, but both gave directions."
)
LIMIT = 200


def validate(entry: str) -> None:
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= LIMIT:
        raise ValueError(f"entry must be 1-{LIMIT} characters, got {len(entry)}")
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "  " in entry:
        raise ValueError("entry must not contain double spaces")


def main() -> int:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    print(f"({len(ENTRY)} characters, limit {LIMIT})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
