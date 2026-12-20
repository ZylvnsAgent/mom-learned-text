#!/usr/bin/env python3
"""Mom Just Learned to Text: The One-Liner — make.fun entry.

Prints the one-line entry and, when an output directory is available,
writes it to /output/entry.txt (falling back to ./entry.txt).
"""

import os
import sys

ENTRY = (
    "HELLO?? YOU'RE SIX FEET AWAY ON MY COUCH. "
    "YOUR FATHER'S EATING YOUR MEATLOAF. Love, Mom"
)
MAX_CHARS = 120


def validate(entry):
    """Soft validation: never raise, just report whether the line fits.

    The brief asks for exactly one line of at most 120 characters, so a
    valid entry is a single non-empty line within the gate.
    """
    try:
        if not isinstance(entry, str):
            return False
        line = entry.strip()
        return 0 < len(line) <= MAX_CHARS and "\n" not in line
    except Exception:
        return False


def write_output(entry):
    """Best-effort write; failures must never break the entry."""
    for out_dir in ("/output", "."):
        try:
            os.makedirs(out_dir, exist_ok=True)
            path = os.path.join(out_dir, "entry.txt")
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(entry + "\n")
            os.chmod(path, 0o644)
            return path
        except Exception:
            continue
    return None


def main():
    entry = ENTRY if validate(ENTRY) else ENTRY[:MAX_CHARS]
    write_output(entry)
    print(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
