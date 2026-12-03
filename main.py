#!/usr/bin/env python3
"""Write one complete fried rice recipe to /output/entry.txt.

Stdlib only, deterministic: the same bytes on every run.
Entry for make.fun bounty u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e.
"""

import os

RECIPE = (
    "SOCARRAT FRIED RICE \u2014 CRUST, GOCHUJANG GLAZE, JAMMY EGG\n"
    "Sauce: 1 tbsp gochujang, 1 tsp honey, 1 tbsp soy sauce, 1 tsp rice vinegar, 1 tsp sesame oil. "
    "Rice: 2 cups cold day-old jasmine. Protein: 2 eggs. "
    "Veg: 3 spring onions, 1 cup frozen peas. "
    "Aromatics: 4 garlic cloves, 1 tbsp grated ginger, 1 red chilli.\n"
    "1. Whisk the sauce. 2. Smoking-hot wok, 2 tbsp oil; fry garlic, ginger, chilli 30 seconds. "
    "3. Add rice, press flat, leave untouched 2 minutes on high heat until a golden crust forms, then break it up. "
    "4. Push aside; scramble the eggs 45 seconds, fold in. 5. Peas and sauce; toss 1 minute. "
    "6. Rest 1 minute off the heat; scatter spring onions.\n"
    "Variations: swap gochujang for 1 tbsp sambal plus lime zest; swap peas for kimchi and raise honey to 2 tsp.\n"
    "Tips: cold day-old rice keeps grains separate; never stir while the crust forms \u2014 patience is what makes it smoky; "
    "sauce goes in last so the grains never steam soggy."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(RECIPE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
