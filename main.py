#!/usr/bin/env python3
"""What You'd Do With Your Last $100 — a one-line make.fun entry.

The program validates the entry line against every bounty gate, then writes
exactly that line to /output/entry.txt. Python 3.13, standard library only,
no network access.

Gate (from the kit's competition.yaml): the output must be UTF-8 text of
1–280 characters, not only whitespace, saying exactly what the entrant would
spend their last $100 on and why.
"""

from __future__ import annotations

import hashlib
import os
import sys

LINE = "I'd buy $100 of instant noodles and a lottery ticket, because if I'm going broke anyway I might as well go broke with hope and seasoning."

MIN_LENGTH = 1
MAX_LENGTH = 280
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> str:
    """Check the entry line against the bounty gates, or raise ValueError."""
    if not line or not line.strip():
        raise ValueError("entry line must not be empty or only whitespace")
    if not MIN_LENGTH <= len(line) <= MAX_LENGTH:
        raise ValueError(
            f"entry line must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(line)}"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if line != line.strip():
        raise ValueError("entry line must not start or end with whitespace")
    if ".." in line:
        raise ValueError("entry line must not contain '..'")
    sentences = [part for part in line.split(".") if part.strip()]
    if len(sentences) != 1 or not line.endswith("."):
        raise ValueError("entry line must be exactly one sentence ending with '.'")
    if len(line.encode("utf-8")) != len(line):
        raise ValueError("entry line must be plain ASCII")
    return line


def write_entry(line: str, path: str = OUTPUT_PATH) -> None:
    """Write the line to path with no trailing newline, mode 0644."""
    folder = os.path.dirname(path)
    os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="ascii", newline="") as handle:
        handle.write(line)
    os.chmod(path, 0o644)


def main() -> int:
    try:
        entry = validate(LINE)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    write_entry(entry)
    digest = hashlib.sha256(entry.encode("ascii")).hexdigest()
    print(f"wrote {len(entry)} characters to {OUTPUT_PATH} (sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
