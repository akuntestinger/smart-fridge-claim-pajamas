#!/usr/bin/env python3
"""Write the make.fun entry line to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Fourth 2 AM opening: whoever claims the man in pajamas staring at "
    "the butter, please come collect him before he starts naming the "
    "leftovers."
)


def entry_line() -> str:
    """Return the locked entry sentence, validated against the gate."""
    assert 1 <= len(ENTRY) <= 180
    return ENTRY


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(entry_line() + "\n", encoding="utf-8")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
