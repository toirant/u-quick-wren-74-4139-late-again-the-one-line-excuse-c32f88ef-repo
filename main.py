#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off.

Writes the single funniest one-line excuse for arriving late to
/output/entry.txt: one sentence, under 140 characters, believable
enough that someone walking in late could actually say it.

The joke: a hearse is the one vehicle on the road nobody dares
overtake, and "it felt rude" turns a traffic delay into manners.
"""

import os
import sys

# The entry: one sentence, 57 characters.
ENTRY = "I got stuck behind a hearse and it felt rude to overtake."

MAX_CHARS = 140


def main() -> int:
    text = ENTRY.strip()
    if not text:
        print("error: entry is empty", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"error: entry is {len(text)} chars, over {MAX_CHARS}", file=sys.stderr)
        return 1
    # Exactly one sentence: a single full stop, at the very end.
    if text.count(".") != 1 or not text.endswith("."):
        print("error: entry must be exactly one sentence", file=sys.stderr)
        return 1
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote entry ({len(text)} chars): {text}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
