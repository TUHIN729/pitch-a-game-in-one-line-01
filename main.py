#!/usr/bin/env python3
"""Pitch a Game in One Line - entry program.

Writes a single one-line game pitch to /output/entry.txt.
Deterministic: the same output on every run. No randomness, no time,
no network, no reads outside this repository.
"""

import os

PITCH = (
    "MOONLIGHTER: Every night you repaint the moon \u2014 "
    "too full and the tides flood the town; "
    "too thin and the ships run aground."
)

# Sealed gate: /output/entry.txt must be UTF-8 text of 1 to 140
# characters, not only whitespace. Fail loudly here rather than
# shipping an entry the gate would refuse.
assert 1 <= len(PITCH) <= 140 and PITCH.strip(), "pitch fails the gate"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
