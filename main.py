"""Write the competition entry to the output directory.

The entry text lives in entry.txt next to this file. This program copies
it to the grader's output location, validating it first.
"""

import os
from pathlib import Path


def entry_file() -> Path:
    """Path of the entry text shipped beside this program."""
    return Path(__file__).resolve().parent / "entry.txt"


def read_entry() -> str:
    """Read the entry text as UTF-8."""
    return entry_file().read_text(encoding="utf-8")


def validate(text: str) -> None:
    """Check the entry against the competition gate."""
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry must be 1-1000 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\x00" in text:
        raise ValueError("entry must not contain NUL characters")


def output_file() -> Path:
    """Where the grader expects the entry."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(out_dir) / "entry.txt"


def main() -> None:
    text = read_entry()
    validate(text)
    target = output_file()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
