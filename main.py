"""Writes one upgraded-egg breakfast line to /output/entry.txt."""

import os
from pathlib import Path

LINE = (
    "Melt a teaspoon of white miso into butter, fry the egg in the foam "
    "under a lid, and spoon it over toast: crisp edges, jammy yolk, "
    "deep savory-sweet richness."
)

MAX_CHARS = 180


def check(line: str) -> str:
    """The bounty wants one plain-text line under 180 characters."""
    assert "\n" not in line, "entry must be a single line"
    assert len(line) < MAX_CHARS, f"entry is {len(line)} chars, limit {MAX_CHARS}"
    assert "http" not in line and "#" not in line, "no URLs or hashtags"
    return line


def main() -> None:
    out_dir = Path("/output") if os.path.isdir("/output") else Path("output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(check(LINE) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
