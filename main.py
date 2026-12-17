"""Houseplant's One-Line Complaint: Comedy Sprint.

A week without water, answered with brittle dignity
and a photosynthesis twist. Cap: 160 characters.
"""

import os

text_message = (
    "Day seven without water: I've started photosynthesizing "
    "your excuses, and frankly, they're mostly shade."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text_message)


if __name__ == "__main__":
    main()
