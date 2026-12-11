"""Funniest One-Line Excuse for Being Late.

Writes a single excuse line (at most 200 characters) to /output/entry.txt.
"""

import os

ENTRY = "Sorry I'm late \u2014 my smart fridge locked me in the kitchen until I ate the yogurt that expired in 2019."

MAX_CHARS = 200
OUT_PATH = "/output/entry.txt"


def validate_entry(entry: str) -> None:
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-200 characters, got {len(entry)}")
    if entry.strip() == "":
        raise ValueError("entry must not be only whitespace")


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(OUT_PATH, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
