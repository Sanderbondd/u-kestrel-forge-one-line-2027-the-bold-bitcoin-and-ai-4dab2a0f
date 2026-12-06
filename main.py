#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single bold, checkable prediction that ties Bitcoin and AI
together in 2027 to $MAKEFUN_OUTPUT_DIR/entry.txt (falling back to
/output/entry.txt when the variable is not set).

Standard library only. Deterministic, no network access, no randomness.
"""

import argparse
import os
import sys

# The entry: one line, 144 characters (limit: 180).
ENTRY = (
    "By December 2027, an AI agent will earn, hold, and spend its first "
    "Bitcoin salary \u2014 on-chain, taxed, and without a human ever "
    "touching its keys."
)

MAX_CHARS = 180
REQUIRED_WORDS = ("Bitcoin", "AI", "2027")


def output_path() -> str:
    """Return the path of the entry file from the output directory."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def validate(line: str) -> None:
    """Check the entry against the competition gate.

    The gate wants /output/entry.txt to hold UTF-8 text of 1 to 180
    characters, on a single line, not only whitespace. Raises
    ValueError (or UnicodeEncodeError) on any failure.
    """
    if not isinstance(line, str):
        raise ValueError("entry is not text")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters; gate requires 1 to {MAX_CHARS}"
        )
    if not line.strip():
        raise ValueError("entry is only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    # The judge's first criterion: the line must name Bitcoin, AI and 2027.
    for anchor in REQUIRED_WORDS:
        if anchor not in line:
            raise ValueError(f"entry does not name {anchor}")
    line.encode("utf-8")  # raises UnicodeEncodeError if not encodable


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Write the 2027 Bitcoin-and-AI prediction to entry.txt."
    )
    parser.add_argument(
        "--out-dir",
        default=None,
        help="Output directory (overrides $MAKEFUN_OUTPUT_DIR).",
    )
    args = parser.parse_args(argv)

    # Validate the entry against the gate before writing anything.
    validate(ENTRY)

    out_dir = args.out_dir or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    path = os.path.join(out_dir, "entry.txt")

    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")

    # Read the file back and verify it holds exactly the intended line.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY + "\n":
        raise ValueError(
            f"read-back mismatch: file holds {written!r}, expected {ENTRY!r}"
        )
    validate(written.rstrip("\n"))

    print(f"Wrote {len(ENTRY)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
