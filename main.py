#!/usr/bin/env python3
"""The 2 AM Fridge Excuse: one line, fridge's own voice, under 15 words."""

import os

LINE = "At 2 a.m. I dimmed my light, played dead, and you still ate everything."


def main() -> None:
    words = LINE.split()
    assert len(words) < 15, f"too many words: {len(words)}"
    assert len(LINE) <= 100, f"too many chars: {len(LINE)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
