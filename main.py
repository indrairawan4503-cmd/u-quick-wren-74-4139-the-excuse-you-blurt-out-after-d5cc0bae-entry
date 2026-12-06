#!/usr/bin/env python3
"""Variant C - The Excuse You Blurt Out After Wiping Production.

One-line excuse, angle: instant denial + absurd literalism.
The developer denies deleting prod in a way that proves he did.
"""

import os

LINE = "Technically I didn't delete prod \u2014 I only promoted the empty database to prod. The rows are all still there, just in no particular order."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        pass


if __name__ == "__main__":
    main()
