#!/usr/bin/env python3
"""Writes the one-line entry to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR)."""
import os

LINE = "Sorry, I saw 38 devices, a microwave, and your neighbour's baby monitor all grab my one antenna at once, so I faked my own death for twelve seconds."

def main():
    assert 1 <= len(LINE) <= 200, len(LINE)  # gate: 1-200 characters
    assert "\n" not in LINE and LINE.strip() == LINE  # one line, no padding
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)

if __name__ == "__main__":
    main()
