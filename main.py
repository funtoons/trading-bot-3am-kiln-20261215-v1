"""Funniest 3 AM Trading Bot Status Line entry.

Writes one deterministic status line to /output/entry.txt.
"""

import os

ENTRY = (
    "03:12 status: good news, liquidation is no longer possible. "
    "Bad news: I sold everything at 03:11 for -31%."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
