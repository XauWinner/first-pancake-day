#!/usr/bin/env python3
"""First Pancake Day: a tiny invented holiday for today, in one line.

Every batch of pancakes begins with one ugly first pancake, and today
that pancake is the holiday: the cook eats it standing at the stove,
with their fingers, as cook's tax. No witnesses, and no sharing it.
Stdlib only, fully deterministic: no clock, no network, no randomness.
"""
import os

HOLIDAY = (
    "First Pancake Day: eat the hot, ugly first pancake standing at the stove, "
    "with your fingers \u2014 cook's tax, no witnesses, no sharing."
)
MAX_CHARS = 140  # sealed gate: UTF-8 text of 1 to 140 characters


def guard(text):
    """Enforce the sealed gate; raise ValueError on any violation."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("entry must be non-whitespace text")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} characters, over the 140 gate")
    text.encode("utf-8")  # raises if the text cannot be written as UTF-8
    return text


def main():
    text = guard(HOLIDAY)
    out = "/output/entry.txt"
    if not os.path.isdir("/output"):
        out = os.path.join(os.getcwd(), "entry.txt")
    with open(out, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
    print(f"wrote {out}: {len(text)} characters")


if __name__ == "__main__":
    main()
