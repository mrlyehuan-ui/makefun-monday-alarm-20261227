#!/usr/bin/env python3
"""Monday alarm excuse: writes the final entry to /output/entry.txt."""
import os

ENTRY = (
    "Marcus set my alarm for his 5:30 bakery shift and two proofing "
    "checks; Monday at seven it woke his rival instead. "
    "My alarm works for Marcus."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
