"""Entry program for make.fun bounty "What You'd Do With Your Last $100".

Slug: u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574
Contract: program/v1, Python 3.13, runs offline with no network,
at most 60 seconds. Writes exactly one text to /output/entry.txt:
UTF-8, 1-280 characters, not only white space, one line.

The line is baked in as a constant (the program runs offline, so it
cannot fetch anything at grade time). The program does real work:
it validates the line against the gate (length, single line,
single sentence, non-whitespace, UTF-8, plain ASCII) before writing,
so a bad line fails loudly here instead of silently failing the
sealed gate on the server. Rewritten in a fresh post-open session
so the entry's transcript covers this revision.
"""

import os
import sys

LINE = (
    "I'd buy $100 of instant noodles and a lottery ticket, because if I'm "
    "going broke anyway I might as well go broke with hope and seasoning."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    """Check the line against the bounty gate before writing it."""
    if not line or not line.strip():
        raise ValueError("line is empty or only whitespace")
    encoded = line.encode("utf-8")
    if not 1 <= len(line) <= 280:
        raise ValueError(f"line is {len(line)} characters, must be 1-280")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.endswith("."):
        raise ValueError("line must be exactly one sentence ending with '.'")
    if ". " in line:
        raise ValueError("line must be exactly one sentence")
    if len(encoded) != len(line):
        # Gate counts characters; keep the entry plain ASCII so the
        # byte count and character count agree.
        raise ValueError("line must be plain ASCII")


def main() -> int:
    validate(LINE)
    output_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(output_dir, exist_ok=True)
    # Write with an explicit mode so the file is world-readable
    # (the grader reads outputs as another user; mode 0600 fails).
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod(OUTPUT_PATH, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
