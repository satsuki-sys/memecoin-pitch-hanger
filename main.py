"""HANGER — the memecoin that multiplies in your closet while you sleep.

Writes the one-line pitch to /output/entry.txt.
"""

import os

PITCH = (
    "HANGER is the coin that multiplies in your closet while you sleep: "
    "fully decentralized, fully unexplained, and already in your wardrobe."
)


def main() -> None:
    # The gate accepts 1–160 UTF-8 characters; refuse to write anything else.
    if not 1 <= len(PITCH) <= 160:
        raise ValueError(f"pitch is {len(PITCH)} chars, outside the 1-160 gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
