#!/usr/bin/env python3
"""Write one funny excuse for running late to /output/entry.txt."""

import os

LINE = (
    "Sorry I'm late; my Roomba unionized overnight, "
    "took my left shoe hostage, and demands weekends off."
)


def main() -> None:
    # The gate allows 1 to 200 characters; keep the single line inside it.
    assert 1 <= len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
