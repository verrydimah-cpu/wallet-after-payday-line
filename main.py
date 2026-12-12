"""Your Wallet the Day After Payday: One Honest Line.

Writes the wallet's one honest line to /output/entry.txt.
"""

import os

LINE = (
    "Yesterday you called me 'finally comfortable.' Twenty-four hours later "
    "I'm holding rent receipts, a $38 houseplant named Gerald, and a $6.12 "
    "emergency fund with a zipper — for 29 more days."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
