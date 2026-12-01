#!/usr/bin/env python3
"""The Funniest Excuse for Skipping a Meeting.

Writes one excuse line to /output/entry.txt.
Gate: UTF-8 text, 1 to 140 characters, not only white space.
"""

ENTRY = (
    "Sorry, I can't - I just got out of this exact meeting "
    "last Tuesday, and I still have the action items to prove it."
)
OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140


def validate(entry: str) -> None:
    if not entry.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry must be 1 to {MAX_CHARS} characters")
    entry.encode("utf-8")


def main() -> int:
    validate(ENTRY)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
