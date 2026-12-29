#!/usr/bin/env python3
"""Entry: Your Umbrella Broke in the Rain: One Sentence, Its Funniest Excuse.

Writes the umbrella's own one-sentence excuse to /output/entry.txt.
Stdlib only. Deterministic.
"""

import os

LINE = (
    "I flipped inside out at the crosswalk because that gust hit me sideways "
    "while you were sprinting to your morning meeting, and honestly, holding "
    "together would have been showing off."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"line is {len(text)} chars, must be 1-200"
    assert text.count(".") == 1, "must be exactly one sentence"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
