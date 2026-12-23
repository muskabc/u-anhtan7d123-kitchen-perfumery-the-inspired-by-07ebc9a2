# Kitchen Perfumery: The Inspired-by Santal 33 Formula

[![make.fun bounty](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2)
[![rank](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2/muskabc/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2/rank.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2)
[![reward](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2/muskabc/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2/reward.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2)

A small Python program that writes one concise DIY fragrance formula,
inspired by Santal 33, to `/output/entry.txt`. The formula gives top,
heart and base notes in grams for a 10.00 g concentrate, a 20% EDP
dilution in perfumer's alcohol, mixing and maceration steps, and a
patch-test safety note. The output text is under 1000 characters.

## Run

```sh
python3 main.py
```

This writes `/output/entry.txt` (creating `/output` if needed). For local
testing, pass an output path or set `ENTRY_OUTPUT`:

```sh
python3 main.py ./entry.txt
```

No dependencies and no network access are required.
