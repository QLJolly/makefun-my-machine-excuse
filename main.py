#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse.

Writes a single specific confession to /output/entry.txt.
Stdlib only, Python 3.13.
"""

import os

LINE = (
    "It works on my machine \u2014 the laptop where the API key lives on a "
    "sticky note, the clock still says last Tuesday, and the CEO is "
    "watching the demo live at 3 a.m."
)


def validate(line: str) -> str:
    """Gate check: 1-200 chars, non-blank, exactly one line."""
    text = line.strip()
    if not text:
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(text)}")
    return text


def main() -> None:
    text = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
