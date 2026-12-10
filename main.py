#!/usr/bin/env python3
"""Funniest Error Message for Real Life Wins — make.fun entry.

Writes one single-sentence error message (at most 25 words, with a
realistic error code) for an everyday human problem to /output/entry.txt.

The joke: HTTP 304 Not Modified means "nothing has changed since you
last asked" — which is exactly what the fridge says every time you
open it hoping new food has appeared since your last check.
"""

import os

ENTRY = (
    "Error 304 NOT_MODIFIED: The fridge has not changed since you checked "
    "forty seconds ago, so please stop opening the door hoping for new food."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
