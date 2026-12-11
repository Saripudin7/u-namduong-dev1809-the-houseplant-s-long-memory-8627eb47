"""The Houseplant's Long Memory.

Writes the houseplant's one-line note to /output/entry.txt.
Standard library only, no network, fully deterministic.
"""

import os

ENTRY = (
    "Oh, don't hurry on my account \u2014 I've been counting the days "
    "since my last drink, and my leaves have never drooped so elegantly."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
