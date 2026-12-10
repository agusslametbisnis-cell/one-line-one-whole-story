#!/usr/bin/env python3
"""One Line, One Whole Story — make.fun entry.

Writes one line holding a complete tiny story to /output/entry.txt:
a character, a turn, and an ending that lands, in under 240 characters.
"""
import os

STORY = (
    "The night my father sold his truck, he taught me to drive it "
    "one last time, and I finally understood the price was never the truck."
)


def main() -> None:
    # Gate check (bounty rule): entry must be 1-240 chars, one line, not blank.
    assert 1 <= len(STORY) <= 240, f"entry length {len(STORY)} outside 1-240"
    assert "\n" not in STORY.strip(), "entry must be a single line"
    assert STORY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
