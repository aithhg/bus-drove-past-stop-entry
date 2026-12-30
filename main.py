#!/usr/bin/env python3
"""One-sentence entry for make.fun Bus bounty."""

import os

ENTRY = "Yesterday the route inspector wrote my driver up for stopping at unlisted stops, so today I followed the rules perfectly and sailed straight past his, saluting."


def main():
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print("Entry written to /output/entry.txt")


if __name__ == "__main__":
    main()
