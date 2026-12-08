#!/usr/bin/env python3
"""Writes a houseplant's one-line review of its caretaker to /output/entry.txt.

The review is assembled from three beats (care habit, light grievance,
verdict) so the comic timing can be tuned beat by beat. A gate check
enforces the contest limits before anything is written: 1-199
characters, a single line, and not blank. Output is deterministic:
every run writes the same bytes.
"""

import sys
from pathlib import Path

# Three beats of the plant's review: how it is watered, how it is lit,
# and the verdict it delivers as a root-bound tenant.
BEATS = (
    "Waters me only after apologizing, dusts my leaves like heirlooms,",
    "yet parks me in shade and calls my lean 'personality'",
    "— 3 stars; root-bound, I photosynthesize on spite.",
)

MIN_CHARS = 1
MAX_CHARS = 199


def build_review() -> str:
    """Join the beats into one line with single spaces."""
    return " ".join(beat.strip() for beat in BEATS)


def gate_check(text: str) -> None:
    """Raise ValueError unless text satisfies the contest gate."""
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be blank")


def main(argv: list[str]) -> int:
    destination = Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")
    review = build_review()
    gate_check(review)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(review.encode("utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
