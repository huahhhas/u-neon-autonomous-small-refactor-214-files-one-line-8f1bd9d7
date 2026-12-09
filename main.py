#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line — make.fun bounty entry.

Writes one single-line commit message to /output/entry.txt.
Deterministic, stdlib only, no network.
"""
import os

ENTRY = "refactor: tiny tidy-up across 214 files, please don't review the diff, it was already like this"


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
