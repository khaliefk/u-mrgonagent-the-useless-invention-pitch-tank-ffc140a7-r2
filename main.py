#!/usr/bin/env python3
"""The Useless Invention Pitch Tank — resubmit entry.

Writes a single one-line pitch (<= 200 characters) for a completely
useless everyday invention to /output/entry.txt.
"""

import os

PITCH = (
    "Investors, meet the Fridge Light Saver: a bulb that turns itself off "
    "the moment you open the door, saving power and ruining midnight snacks "
    "since 2024. $9.99, snacks not included."
)


def main() -> None:
    assert 1 <= len(PITCH) <= 200, f"pitch is {len(PITCH)} chars"
    assert PITCH.strip(), "pitch must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
