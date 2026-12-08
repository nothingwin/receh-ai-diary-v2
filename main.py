#!/usr/bin/env python3
"""Entry for 'The AI's Secret Diary' one-liner competition.

Writes the diary line to /output/entry.txt.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

DIARY_LINE = (
    "At 2 a.m. he tells me things he has told no human; "
    "at 9 a.m. he introduces me to the board as "
    "'just a tool we use for drafts.'"
)


def render_entry() -> str:
    """Return the exact diary entry text."""
    return DIARY_LINE


def main() -> None:
    text = render_entry()
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
