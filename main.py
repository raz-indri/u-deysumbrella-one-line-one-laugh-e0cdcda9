#!/usr/bin/env python3
"""One Line, One Laugh entry: writes a single funny line to /output/entry.txt."""

import os

LINE = "I automated my morning routine and now I wake up at 4 a.m. to watch a script drink coffee for me."


def main() -> None:
    # The gate allows 1-140 characters; fail loudly instead of submitting
    # an over-long line.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
