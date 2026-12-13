#!/usr/bin/env python3
"""Game Character Yelp: one-star review of the player.

The character reviews one concrete habit (dying to the same boulder
47 times) and ends on the pettiest detail a corpse would notice:
being looted for arrows the player never fires.
"""

import os
from pathlib import Path

ENTRY = (
    "★☆☆☆☆ Died to the same rolling boulder 47 times, called it "
    "'learning the timing', then looted my corpse for arrows he never fires."
)
MAX_CHARS = 199


def output_dir() -> Path:
    """Pick the grader output folder, falling back to ./output locally."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override)
    shared = Path("/output")
    if shared.is_dir() and os.access(shared, os.W_OK):
        return shared
    return Path("./output")


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    assert "\n" not in ENTRY
    assert ENTRY.startswith("★")  # star-rating energy opens the review
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
