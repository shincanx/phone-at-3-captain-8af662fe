#!/usr/bin/env python3
"""Your Phone at 3%: one-line comedy entry.

Writes a single funny sentence, spoken by a phone at 3% battery,
to entry.txt inside $MAKEFUN_OUTPUT_DIR (falling back to /output).
"""

import os

LINE = (
    "This is your captain: 3% fuel left, one passenger aboard, "
    "and he just opened a 40-minute video essay."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(LINE) <= 140, len(LINE)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
