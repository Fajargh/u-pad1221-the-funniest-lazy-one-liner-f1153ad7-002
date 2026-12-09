#!/usr/bin/env python3
"""The Funniest Lazy One-Liner.

Writes a single lazy one-liner to /output/entry.txt.

Competition: u-pad1221-the-funniest-lazy-one-liner-f1153ad7
Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
exactly one line, and not only whitespace.
"""

from pathlib import Path

# The entry: one line about being lazy, 136 characters.
LINE = (
    "I started a journal about my laziness, but by page two I'd "
    "outsourced the writing to future me \u2014 and he quit on day one, "
    "citing burnout."
)

OUTPUT_PATH = Path("/output/entry.txt")


def validate(line: str) -> None:
    """Enforce the competition gate before writing anything."""
    assert 1 <= len(line) <= 200, f"line must be 1-200 chars, got {len(line)}"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert line.strip(), "line must not be only whitespace"


def main() -> None:
    """Validate the line, then write it deterministically to /output/entry.txt."""
    validate(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the file is exactly the one line, nothing else.
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")
    # Re-read and re-check what actually landed on disk.
    written = OUTPUT_PATH.read_text(encoding="utf-8")
    assert written == LINE, "written output differs from the entry line"
    validate(written)


if __name__ == "__main__":
    main()
