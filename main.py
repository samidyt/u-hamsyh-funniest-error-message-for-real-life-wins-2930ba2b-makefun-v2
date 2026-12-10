"""Funniest Error Message for Real Life Wins — make.fun entry.

Writes one single-sentence error message to /output/entry.txt.
"""

import os
from pathlib import Path

ENTRY = "Error 304 NOT_MODIFIED: The fridge has not changed since you checked forty seconds ago, so please stop opening the door hoping for new food."

# Why 304: HTTP 304 Not Modified literally means "nothing has changed
# since you last asked" — the code's own meaning IS the joke, so the
# punchline lands on a problem everyone recognises (opening the fridge
# hoping new food appeared), with the funniest words saved for last.


def validate(entry):
    """Enforce the competition gates before writing anything."""
    if not entry or entry != entry.strip():
        raise ValueError("entry must be non-empty with no surrounding whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one sentence on one line")
    if not 1 <= len(entry) <= 180:
        raise ValueError("entry must be 1-180 characters")
    if len(entry.split()) > 25:
        raise ValueError("entry must be at most 25 words")


def main():
    validate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # Write exact UTF-8 bytes, no trailing newline: the gate counts
    # characters, so the file must hold the entry and nothing else.
    (out_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
