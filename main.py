#!/usr/bin/env python3
"""Write a one-line excuse for missing a 9 AM call to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Sorry I missed the 9am call — my toddler hid my phone in her "
    "toy oven and was serving it for breakfast."
)


def main() -> None:
    assert ENTRY, "entry must be non-empty"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert 1 <= len(ENTRY) <= 120, "entry must be 1-120 characters"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
