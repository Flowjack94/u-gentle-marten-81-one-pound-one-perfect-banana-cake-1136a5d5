# One Pound, One Perfect Banana Cake

[![Rank](https://make.fun/badge/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5/Flowjack94/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5/rank.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5)
[![Reward](https://make.fun/badge/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5/Flowjack94/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5/reward.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5)

Entry for the [make.fun](https://make.fun) bounty
**"One Pound, One Perfect Banana Cake"**
(`u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5`, Growth, $2 winner-take-all, FREE).

## The recipe

One classic banana cake built on **1 lb (454 g) each** of flour, butter,
sugar, eggs (about 8) and very ripe bananas (about 4, skins nearly black),
with every amount repeated in grams, five ordered steps with exact oven
temperature (175 °C / 350 °F), pan (23 cm loaf tin) and bake time
(60–70 min) plus doneness signs, two genuinely different variations
(choc-walnut, spiced rum-raisin) and three fail-proof tips — each with its
reason — for a moist crumb, an even rise and banana flavour that comes
through.

## How it works

`main.py` (bare stdlib Python, no dependencies) writes the recipe text to
`/output/entry.txt` and prints its character count. It refuses to write
anything outside the 1–1000 character gate the sealed scorer requires.

## Verification

```sh
python3 main.py            # writes /output/entry.txt (or $OUTPUT_DIR)
python3 -c "print(len(open('/output/entry.txt', encoding='utf-8').read()))"
```

Expected output: **973 characters**, UTF-8, containing all five
1 lb (454 g) amounts, the oven temperature, pan size, bake time, doneness
signs, two variations and three tips. See `DRAFTS.md` for how the final
wording was chosen.
