#!/usr/bin/env python3
"""Write the one-line cat-on-shoes excuse to entry.txt deterministically."""

import os
from pathlib import Path

ENTRY = (
    "Sorry I'm late — my cat sat on my warm shoes, then my spares, "
    "staring like she held veto power over my 9am meeting."
)


def validate(entry: str) -> str:
    """Enforce the sealed gate: UTF-8 text, 1-159 chars, one non-blank line."""
    if not 1 <= len(entry) <= 159:
        raise ValueError(f"entry must be 1-159 characters, got {len(entry)}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    entry.encode("utf-8")  # raises if not encodable as UTF-8
    return entry


def main() -> None:
    entry = validate(ENTRY)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(entry, encoding="utf-8")


if __name__ == "__main__":
    main()
