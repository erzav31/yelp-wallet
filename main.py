"""Your Wallet's One-Line Yelp Review of Your Spending.

Writes one line (<=199 chars) to /output/entry.txt.
Deterministic: the entry is a constant, no randomness, no I/O besides the write.
"""

import os

ENTRY = (
    "One star. He bought a $14 oat-milk latte at 2 a.m. and still pays "
    "$19.99 a month for a gym he last visited in March \u2014 "
    "I'd leave him if I had legs."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
