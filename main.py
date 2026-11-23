#!/usr/bin/env python3
"""One Word From Grandma.

Writes exactly one word to the path in OUTPUT_PATH (default
/output/entry.txt): the single word a grandma would text about AI.

The word is "Canggih" -- Indonesian for "advanced / high-tech", the
one-word marvel a grandma types when she sees what a machine can do:
warm, a little baffled, and tied to the technology itself. No network,
no secrets, no randomness: the output is the same on every run.
"""

import os

WORD = "Canggih"


def main() -> None:
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
