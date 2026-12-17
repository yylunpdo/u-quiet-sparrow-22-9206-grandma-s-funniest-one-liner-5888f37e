#!/usr/bin/env python3
"""Grandma's Funniest One-Liner: a 120-character grandma text.

The flooded angles are bingo, caps lock, passwords, Sunday
dinner and good-morning pictures. This grandma is not confused
by a phone at all -- she is dating, carefully, on her own
terms. Ten years a widow, she has granted the widower at
church exactly one hand, and she picked the one that aches.
Romance, rationed by a woman who knows precisely what she
is giving away and what it is worth to her.
"""

import os

LINE = (
    "Your grandpa's been gone ten years, so I let the widower "
    "at church hold my hand, dear — but only the arthritic one."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
