#!/usr/bin/env python3
"""Writes the one-line entry to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR)."""
import os

LINE = "Sorry, I saw 38 devices, a microwave, and your neighbour's baby monitor all grab my one antenna at once, so I faked my own death for twelve seconds."

def check(line):
    """Gate guards: 1-200 characters, exactly one unpadded line."""
    assert 1 <= len(line) <= 200, len(line)
    assert "\n" not in line and line.strip() == line
    return line


def main():
    line = check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as f:
        f.write(line)
    print(line)

if __name__ == "__main__":
    main()
