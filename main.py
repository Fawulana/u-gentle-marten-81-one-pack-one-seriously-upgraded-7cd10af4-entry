"""Miso brown-butter ramen carbonara: one pack of instant noodles, seriously upgraded.

Writes the complete recipe as UTF-8 text to /output/entry.txt.
Deterministic: the same fixed text on every run, no randomness, no I/O
besides the single output write, stdlib only.
"""

import os

RECIPE = """MISO BROWN-BUTTER RAMEN CARBONARA - 1 pack
BROTH BOOST: 1 tsp white miso, 1 tsp soy sauce, 1 tsp chilli crisp, in 250 ml noodle water.
PROTEIN: 60 g sliced chestnut mushrooms. VEG: 2 spring onions, sliced; a handful of baby spinach. EGG: 1 egg boiled 6.5 min, peeled, halved, plus 1 yolk. TOPPINGS: 20 g grated parmesan, 1 tsp toasted sesame seeds, 1 tsp lime juice.
METHOD: 1. Boil 500 ml water; cook noodles 3 min, drain, keep 250 ml. 2. Melt 15 g butter on medium heat 2 min until nutty brown; fry mushrooms 3 min. 3. Whisk boost into kept water, add noodles, toss 1 min on low heat. 4. Off heat, stir in yolk and parmesan until glossy. 5. Top with halved egg, spinach, spring onions, sesame, lime.
VARIATIONS: Swap mushrooms for 60 g shredded leftover chicken; swap parmesan for 1 tbsp peanut butter for satay style.
TIPS: (1) Brown butter slowly - burnt butter turns bitter. (2) Take pan off heat before the yolk goes in, or it scrambles. (3) Eat at once: the sauce thickens as it cools."""

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
