#!/usr/bin/env python3
"""Entry program for make.fun bounty:
"The Alarm Clock's Funniest Excuse" (u-adzinsyariif).

Writes a single-line excuse, spoken by the alarm clock itself,
to /output/entry.txt (or ./entry.txt when run locally).
Deterministic: the same bytes on every run.
"""

import os
import sys

ENTRY = "I rang at 7. You smacked me so hard I filed for workers' comp and took the day off."


def validate(text: str) -> None:
    """Enforce the bounty gate before writing: UTF-8, 1-100 chars,
    a single line, not only white space."""
    if not text or text != text.strip():
        raise ValueError("entry must not be empty or padded with white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 100:
        raise ValueError(f"entry must be 1-100 characters, got {len(text)}")
    text.encode("utf-8")


def output_path() -> str:
    out_dir = "/output"
    if os.path.isdir(out_dir):
        return os.path.join(out_dir, "entry.txt")
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def main() -> int:
    validate(ENTRY)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
