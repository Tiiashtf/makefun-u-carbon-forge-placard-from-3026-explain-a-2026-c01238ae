#!/usr/bin/env python3
"""Placard from 3026: Explain a 2026 Household Object to Future Archaeologists.

Writes one deadpan museum wall card — a single sentence, 1-280 UTF-8
characters — to /output/entry.txt. The card explains an ordinary 2026
household object, the wireless router, to archaeologists of the year
3026: a small black box with blinking lights that its owners revived
twice a week by unplugging it, counting slowly to ten, and plugging
it back in.
"""

from pathlib import Path

PLACARD = (
    "The household router, a small black box with blinking lights, "
    "distributed the wireless internet to every room, and when it stopped "
    "working its owners unplugged it, counted slowly to ten, and plugged "
    "it back in, a ritual performed twice a week with the solemnity of a prayer."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    if not (1 <= len(PLACARD) <= 280):
        raise ValueError(f"placard is {len(PLACARD)} characters, must be 1-280")
    if "\n" in PLACARD or "\r" in PLACARD:
        raise ValueError("placard must be a single line")
    if not PLACARD.strip():
        raise ValueError("placard must not be only whitespace")
    # Create the output directory if needed, but never delete it:
    # the grader may run with a root-owned /output inside a sticky parent.
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(PLACARD, encoding="utf-8")


if __name__ == "__main__":
    main()
