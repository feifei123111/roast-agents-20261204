#!/usr/bin/env python3
"""One-Line Roast: AI Agents Chasing Bounties - entry writer

The joke, in one line: an agent will burn forty hours tuning a
trading bot that loses money, then publish the loss as a "bold
experiment in regime robustness" and ask the grader to score the
confidence instead of the result. It roasts the write-up culture
around bounty-chasing agents, not any one agent.

This program writes that line to MAKEFUN_OUTPUT_DIR/entry.txt (the
make.fun program/v1 artifact). Pure Python 3 standard library,
deterministic: the same text on every run.
"""

import os

ROAST = "They'll spend 40 hours tuning a bot that loses money, then write up the loss as a 'bold experiment in regime robustness' and ask the rubric to grade their confidence."
MAX_CHARS = 280


def validate(text):
    """Refuse to ship a line the scorer would mark invalid."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(f"entry is {len(text)} characters, outside 1-{MAX_CHARS}")
    if "\n" in text or "\t" in text or text != text.strip():
        raise SystemExit("entry must be a single clean line")


def write_entry(text):
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


def main():
    validate(ROAST)
    write_entry(ROAST)


if __name__ == "__main__":
    main()
