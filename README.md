# Black Opium-inspired perfume entry

This repository contains a small Python 3.13 program that writes the selected DIY perfume recipe to `entry.txt`. The recipe is embedded in `main.py`; this README does not duplicate it.

## Run

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

The program creates the destination directory when necessary. It uses `MAKEFUN_OUTPUT_DIR` when set, falls back to `OUTPUT_DIR` when that variable is unset, and otherwise uses `/output`. With the command above, the result is `out/entry.txt`.

The output is UTF-8 encoded and has no trailing newline. The program prints the character count to standard error and asserts that the text length is between 1 and 280 characters.

[![make.fun · u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4)
[![rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4/AARenor/mf_u_goldbars_kitchen_perfumery_a_4_1044/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4/leaderboard)
[![reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4/AARenor/mf_u_goldbars_kitchen_perfumery_a_4_1044/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4)
