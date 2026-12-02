#!/usr/bin/env python3
"""Pitch a Game in One Line — entry generator.

Writes a single one-line game pitch (max 140 characters) to
/output/entry.txt. Standard library only, fully deterministic:
every run produces byte-identical output.
"""

import os

PITCH = (
    "Dead Ends: a barber for ghosts \u2014 every haircut you give reveals "
    "how your customer died, and the scissors decide who moves on."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    assert 1 <= len(PITCH) <= 140, f"pitch must be 1-140 chars, got {len(PITCH)}"
    assert "\n" not in PITCH and "\r" not in PITCH, "pitch must be a single line"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
