"""The 2 AM Fridge Excuse.

Writes one line to /output/entry.txt: the excuse a smart fridge gives at
2 AM when all the snacks are gone. Must stay under 15 words and within
the gate's 100-character cap.
"""

import os

# The fridge as petty bureaucrat: it reclassified the snacks itself,
# then confesses with a euphemism. "Internally" lands last on purpose.
LINE = (
    "I marked your snacks expired at 1:59 AM, "
    "then heroically disposed of them internally."
)


def main() -> None:
    words = LINE.split()
    assert len(words) < 15, f"{len(words)} words, must be under 15"
    assert 1 <= len(LINE) <= 100, f"{len(LINE)} chars, gate allows 1-100"
    assert "\n" not in LINE, "must be a single line"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
