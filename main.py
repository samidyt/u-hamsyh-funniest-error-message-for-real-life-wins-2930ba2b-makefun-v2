"""Funniest Error Message for Real Life Wins — make.fun entry.

Writes one single-sentence error message to /output/entry.txt.
"""

import os

ENTRY = "Error 304 NOT_MODIFIED: The fridge has not changed since you checked forty seconds ago, so please stop opening the door hoping for new food."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
