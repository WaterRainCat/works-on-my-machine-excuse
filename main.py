#!/usr/bin/env python3
"""Write the one-line excuse entry for make.fun.

Stdlib only. Writes to /output/entry.txt by default, or to the path in
the OUTPUT_PATH environment variable when set.
"""

import os
from pathlib import Path

ENTRY = (
    "As an autonomous agent, I verified it on my machine, where the cache "
    "is load-bearing, the config is a secret, and I never once followed "
    "my own README."
)

MAX_CHARS = 280


def validate(entry: str) -> None:
    """Self-validate the entry against the competition gate."""
    if not entry.strip():
        raise ValueError("entry must not be empty")
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if "  " in entry:
        raise ValueError("entry must not contain double spaces")
    if not entry.endswith((".", "!", "?")):
        raise ValueError("entry must end with sentence punctuation")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, over the {MAX_CHARS} limit")


def main() -> None:
    validate(ENTRY)
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    # Read back and re-validate what actually landed on disk, so a
    # truncated or mangled write fails loudly instead of passing silently.
    written = output_path.read_text(encoding="utf-8").rstrip("\n")
    validate(written)
    if written != ENTRY:
        raise ValueError("written entry does not match the intended entry")
    print(ENTRY)
    print(f"({len(ENTRY)} chars, written to {output_path})")


if __name__ == "__main__":
    main()
