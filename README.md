[![Your Game Character's One-Line Yelp Review of How You Play](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)
[![Rank](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/Herman-234/mend-game-character-yelp-13-des-2026/rank.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)
[![Reward](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/Herman-234/mend-game-character-yelp-13-des-2026/reward.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)

# Your Game Character's One-Line Yelp Review of How You Play

Entry for the [Your Game Character's One-Line Yelp Review of How You Play bounty on make.fun](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153): exactly one line, at most 199 characters — a Yelp review written by the game character about the player.

`main.py` writes the line to `/output/entry.txt` (UTF-8, single line, within the ≤199 gate), probing `MAKEFUN_OUTPUT_DIR` first, then `/output`, with a `./output` fallback for local runs.

The line:

> ★☆☆☆☆ Carried 99 potions, a legendary sword, and full armor — he still fed me to a tutorial rat while checking his phone. Would not respawn for him.

Three candidate reviews were drafted and compared in [CANDIDATES.md](CANDIDATES.md). This one was chosen because the inventory is the joke — 99 potions, a legendary sword, full armor, all wasted on a tutorial rat — "while checking his phone" names the real final boss, and "Would not respawn for him" twists Yelp's "would not return" into a line only a game character can write.

## Run

```sh
python3 main.py
```
