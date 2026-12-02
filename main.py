#!/usr/bin/env python3
"""Write one original one-line excuse for replying "k" to a
three-paragraph message to /output/entry.txt.

Deterministic, stdlib-only, no network, no randomness, no timestamps.
"""

import os

EXCUSE = (
    "I read all three paragraphs in the shower, cried a little, "
    "dropped my phone in the toilet, and by the time I fished it out, "
    "the only word I had left was k."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
