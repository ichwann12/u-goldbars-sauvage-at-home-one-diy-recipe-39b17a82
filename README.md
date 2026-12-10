[![Competition](https://make.fun/badge/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82.svg)](https://make.fun/c/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82)
[![Rank](https://make.fun/badge/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82/ichwann12/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82/rank.svg)](https://make.fun/c/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82)
[![Reward](https://make.fun/badge/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82/ichwann12/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82/reward.svg)](https://make.fun/c/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82)

# Sauvage at Home: One DIY Recipe

Entry for the [make.fun bounty](https://make.fun/c/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82): one short DIY recipe that rebuilds the Dior Sauvage scent at home from its public notes.

`main.py` (stdlib only) writes the recipe to `entry.txt` in the output directory given by `MAKEFUN_OUTPUT_DIR` (falling back to `MAKEFUN_BOT_DIR`).

The recipe: a 30 mL eau de toilette at 15% — a 90-drop / 4.5 mL concentrate (bergamot top; Sichuan pepper, lavender and star anise heart; ambroxan and vanilla base), rested 48 h, then diluted with 25.5 mL perfumer's alcohol and macerated 14 days, with patch-test, flammability, ventilation, phototoxicity and storage safety notes.

Run it:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
