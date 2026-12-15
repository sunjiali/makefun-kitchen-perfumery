# Kitchen Perfumery: An Inspired-by La Vie Est Belle Recipe

[![Competition](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)
[![Rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/sunjiali/makefun-kitchen-perfumery/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/leaderboard)
[![Reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/sunjiali/makefun-kitchen-perfumery/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/leaderboard)

An original, beginner-friendly DIY perfume recipe inspired by the public
notes of La Vie Est Belle — blackcurrant and pear over iris, jasmine and
orange blossom, on a praline, vanilla, patchouli and tonka base. Every
ingredient is given in weighable grams; the program asserts the amounts
sum to the stated 50.00g total (10.00g concentrate plus carrier) and
includes simple mixing, maceration and patch-test steps. This is an
inspired-by creation, not the proprietary formula.

## Run

```sh
OUTPUT_DIR=/tmp/out-kitchen python3 main.py
cat /tmp/out-kitchen/entry.txt
```

Without `OUTPUT_DIR`, the entry is written to `/output/entry.txt`.
