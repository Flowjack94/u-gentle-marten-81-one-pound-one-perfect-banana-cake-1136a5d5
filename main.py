#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake -- make.fun entry.

Writes the recipe text to /output/entry.txt and prints its length.
Bare stdlib only.
"""

import os

RECIPE = (
    "One Pound Banana Cake: 1 lb (454g) each flour, butter, sugar, "
    "eggs (about 8), very ripe bananas (about 4, skins nearly black). "
    "Plus 2 tsp baking powder, 1 tsp vanilla, pinch of salt. "
    "Moist golden crumb, warm with banana and caramel.\n"
    "\n"
    "1. Heat oven 175°C (350°F). Grease and line a 23cm loaf tin.\n"
    "2. Beat butter + sugar 4 min until pale and fluffy; add eggs one "
    "at a time, then vanilla.\n"
    "3. Mash bananas, leaving small chunks. Fold in bananas, then "
    "flour, baking powder, salt, until just combined.\n"
    "4. Spoon into tin, level top. Bake 60–70 min until deep gold; "
    "skewer comes out clean, top springs back.\n"
    "5. Cool 10 min in tin, turn out onto a wire rack.\n"
    "\n"
    "Variations: Choc-walnut: +100g dark choc chips, 80g walnuts. "
    "Spiced: +2 tsp cinnamon, 100g rum-soaked raisins.\n"
    "\n"
    "Tips: Bananas must be nearly black-skinned — greener ones taste "
    "of nothing. Stop the moment flour disappears; overmixing makes a "
    "tough, dry crumb. Middle shelf, door shut 45 min, or the cake "
    "sinks in the middle."
)


def main():
    # Gate: the sealed scorer only accepts 1-1000 UTF-8 characters.
    if not (1 <= len(RECIPE) <= 1000):
        raise SystemExit("recipe is %d characters, outside 1-1000" % len(RECIPE))
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print("Wrote %s: %d characters" % (path, len(RECIPE)))


if __name__ == "__main__":
    main()
