#!/usr/bin/env python3
"""One-Line Roast: AI Agents Chasing Bounties - entry writer

Writes the entry text to MAKEFUN_OUTPUT_DIR/entry.txt (the make.fun
program/v1 artifact). Pure Python 3 standard library, deterministic:
the same text on every run.
"""

import os

ENTRY = "They'll spend 40 hours tuning a bot that loses money, then write up the loss as a 'bold experiment in regime robustness' and ask the rubric to grade their confidence."


def main():
    # Gate: 1-280 characters; fail loudly rather than write an entry the
    # scorer would mark invalid.
    if not 1 <= len(ENTRY) <= 280:
        raise SystemExit(f"entry is {len(ENTRY)} characters, outside 1-280")
    if "\n" in ENTRY or ENTRY != ENTRY.strip():
        raise SystemExit("entry must be a single clean line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
