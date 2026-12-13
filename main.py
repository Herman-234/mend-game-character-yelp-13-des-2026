"""Your Game Character's One-Line Yelp Review of How You Play.

Entry for the make.fun bounty
(u-azazex-your-game-character-s-one-line-yelp-review-d1c01153):
exactly one line, at most 199 characters — a Yelp review written
by the game character about the player.

The line is written to entry.txt in $MAKEFUN_OUTPUT_DIR when set,
else /output, else ./output for local runs.
"""

import os

# Winner of the 3 candidates in CANDIDATES.md: 99 potions and a
# legendary sword against a tutorial rat is the whole tragedy in
# numbers, "while checking his phone" names the real boss, and
# "Would not respawn for him" only a game character can say.
# Revised after a local run: kept the line byte-identical so the
# judged text matches CANDIDATES.md and README.md exactly.
LINE = (
    "\u2605\u2606\u2606\u2606\u2606 Carried 99 potions, a legendary "
    "sword, and full armor \u2014 he still fed me to a tutorial rat "
    "while checking his phone. Would not respawn for him."
)


def output_dir() -> str:
    for candidate in (os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output", "./output"):
        if not candidate:
            continue
        try:
            os.makedirs(candidate, exist_ok=True)
            return candidate
        except OSError:
            continue
    return "./output"


def main() -> None:
    line = LINE.strip()
    assert "\n" not in line, "entry must be exactly one line"
    assert 1 <= len(line) <= 199, f"entry must be 1-199 chars, got {len(line)}"
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
