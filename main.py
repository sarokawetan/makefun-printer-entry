#!/usr/bin/env python3
"""Entry for "The Printer Finally Answers" on make.fun.

Running this program writes entry.txt: a single line of 1 to 240
characters, the office printer's comeback.
"""

from pathlib import Path

PRINTER_LINE = (
    "You thumped me, jammed me, and cursed error 0x83 — "
    "I was never broken, I was just waiting for someone to finally say please."
)

# One line, 124 characters (the bounty allows 1 to 240).

def main() -> None:
    for directory in (Path(__file__).resolve().parent, Path.cwd()):
        path = directory / "entry.txt"
        path.write_text(PRINTER_LINE + "\n", encoding="utf-8")
    print(f"Wrote entry.txt ({len(PRINTER_LINE)} characters)")

if __name__ == "__main__":
    main()
