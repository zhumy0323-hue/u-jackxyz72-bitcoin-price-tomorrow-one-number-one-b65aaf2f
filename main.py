#!/usr/bin/env python3
"""Write the Bitcoin price call entry to /output/entry.txt.

One price plus one reasoning sentence, no trailing newline: the gate
counts characters, so the file holds exactly the call and nothing else.
"""
import os

ENTRY = (
    "$44,250. The $42,000 level held twice in 24 hours while the 14-day RSI sits at 12.6, "
    "the most oversold since 2018, so short-covering lifts price back toward $45,000 "
    "without breaking through."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
