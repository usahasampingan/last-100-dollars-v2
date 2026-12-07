"""What You'd Do With Your Last $100 — make.fun one-liner entry.

Writes the single entry line to /output/entry.txt and validates it
against the bounty gates first. Standard library only, no network.
"""

from pathlib import Path

LINE = "I'd buy $100 of instant noodles and a lottery ticket, because if I'm going broke anyway I might as well go broke with hope and seasoning."

MAX_CHARS = 280
OUTPUT_PATH = Path("/output/entry.txt")


def validate(line: str) -> None:
    """Check the entry line against every bounty gate."""
    if not line or not line.strip():
        raise ValueError("entry line must be non-empty")
    if len(line) != len(line.strip()):
        raise ValueError("entry line must not have leading or trailing whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry line is {len(line)} chars, over the {MAX_CHARS} limit")
    if len(line) < 1:
        raise ValueError("entry line must be at least 1 character")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if not line.isascii():
        raise ValueError("entry line must be plain ASCII")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry line must be exactly one sentence ending with '.'")


def main() -> int:
    validate(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="ascii")
    OUTPUT_PATH.chmod(0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
