#!/usr/bin/env python3
"""One Line: The Fridge at Midnight.

Candidate thinking (pass 1), revised in pass 2
("worked up the nerve" personifies the ingredients and sharpens
the payoff without adding a stock fridge-joke move):
  - fridge owes me an explanation / cheese looking nervous: decent,
    but the nervous-cheese image is a familiar cartoon move.
  - leftovers forgiving me: sweet, not a hard laugh.
  - ingredients finally becoming a meal: true to the midnight stare,
    fresh angle, twist lands at the end. Strongest.
"""
import os
import sys

ENTRY = (
    "I open the fridge at midnight not because I'm hungry, but to see "
    "if the ingredients have finally worked up the nerve to become a meal."
)


def main() -> int:
    if not 1 <= len(ENTRY) <= 280 or "\n" in ENTRY:
        print("entry breaks the gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(out_path, 0o644)
    print(f"wrote {out_path} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
