#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late.

make.fun entry for u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010.
Prints the chosen one-line excuse to stdout and writes the same text to
/output/entry.txt, with no trailing newline in either case. Python 3
standard library only.
"""

import sys
from pathlib import Path

ENTRY = "Traffic was fine \u2014 my bed filed a formal objection and I had to attend the hearing."


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    sys.stdout.write(ENTRY)


if __name__ == "__main__":
    main()
