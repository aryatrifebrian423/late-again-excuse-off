#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off.

Writes one line -- the funniest single excuse for arriving late -- to
/output/entry.txt.

The line: an Uber driver takes the scenic route, and the "scenic route"
turns out to be his entire life story. The joke lands on the twist:
a stock phrase (scenic route) bent into something nobody expects, and
the excuse stays plausible -- anyone who has ridden with a chatty
driver has lived a version of this.

Python 3.13, standard library only, no network, no dependencies.
"""

import os

# The excuse: one sentence, one line, 75 characters.
EXCUSE = "Sorry \u2014 my Uber driver took the scenic route through his entire life story."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The gate requires 1-140 characters, UTF-8, not only whitespace.
    text = EXCUSE.strip()
    if not (1 <= len(text) <= 140):
        raise ValueError(f"excuse is {len(text)} characters, must be 1-140")
    if text.count("\n") != 0:
        raise ValueError("excuse must be a single line")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Write exactly the line, no trailing newline: the file is the entry.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)

    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
