#!/usr/bin/env python3
"""Funniest one-line excuse for being late.

Writes a single line (1-200 characters, UTF-8) to /output/entry.txt.
Standard library only. The line is a fixed, original one-liner:
an absurd hostage negotiation with a goose, no explanation added.
"""

import os

LINE = "A goose held me hostage for my sandwich. I negotiated. It won."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
