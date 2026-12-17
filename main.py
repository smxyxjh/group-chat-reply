#!/usr/bin/env python3
"""Settle a group chat with one decisive reply.

The ruling is written to ``/output/entry.txt`` and printed to stdout,
after confirming it fits the word budget.
"""

import sys
from pathlib import Path

RULING = (
    "Ruling: we are all wrong, dinner is at seven, "
    "and whoever replies next does the dishes."
)


def word_count(text: str) -> int:
    return len(text.split())


def main() -> int:
    if not RULING.endswith("."):
        raise ValueError("ruling must end with a full stop")
    count = word_count(RULING)
    if count < 1 or count > 25:
        raise ValueError(f"reply must stay within 25 words, got {count}")
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(RULING + "\n", encoding="utf-8")
    print(RULING)
    return 0


if __name__ == "__main__":
    sys.exit(main())
