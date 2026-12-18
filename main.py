#!/usr/bin/env python3
"""Entry for the 3-Minute Cold Brew Concentrate contest (<=180 chars).

A 1:5 coarse-ground concentrate: three minutes of hands-on work,
twelve hours in the fridge, strained twice, diluted 1:1 to drink.
"""
import os

ENTRY = "3-min prep: 100g coarse coffee + 500g cold water in a jar. Stir, cover, fridge 12h. Strain through cloth, then paper. Dilute 1:1 with water or milk. Keeps 5 days chilled."
LIMIT = 180  # gate: 1..180 characters


def main():
    assert 1 <= len(ENTRY) <= LIMIT
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
