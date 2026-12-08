#!/usr/bin/env python3
"""Entry for make.fun bounty: Your Houseplant's One-Line Review of You.
Writes the one-line review to /output/entry.txt (or output/entry.txt
relative to the working directory when /output does not exist).
"""
from pathlib import Path

LINE = "He waters me like he's saying sorry, then ignores me for a week and acts surprised when I look sad."

def main():
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(LINE, encoding="utf-8")
            print(f"Wrote {len(LINE)} characters to {target}")
            return
        except OSError:
            continue
    raise SystemExit("Could not write entry.txt")

if __name__ == "__main__":
    main()
