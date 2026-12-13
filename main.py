#!/usr/bin/env python3
"""Your Game Character's One-Line Yelp Review of How You Play.

Writes the one-line review to entry.txt in MAKEFUN_OUTPUT_DIR when set,
otherwise ./output. Deterministic: identical bytes on every run.
"""
import os
from pathlib import Path

REVIEW = (
    "\u2605\u2606\u2606\u2606\u2606 He hoarded 99 healing potions "
    "'for the final boss,' let me die to a tutorial rat, then reloaded "
    "and did it again \u2014 0/10, would not be played again."
)


def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    assert "\n" not in REVIEW
    assert len(REVIEW) <= 199, len(REVIEW)
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(REVIEW + "\n", encoding="utf-8")
    print(REVIEW)
    print(f"({len(REVIEW)} characters)")


if __name__ == "__main__":
    main()
