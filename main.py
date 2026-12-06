"""One Perfect Dish: The Indonesian Recipe Bounty.

Writes a single concrete Indonesian recipe (Nasi Goreng Kampung) to
$MAKEFUN_OUTPUT_DIR/entry.txt. Standard library only.
"""

RECIPE = (
    "NASI GORENG KAMPUNG \u2014 serves 2. Smoky, garlicky wok-fried rice, the grains "
    "crackling in hot oil as kecap manis caramelises at the edges, crowned with a "
    "crisp-edged fried egg \u2014 Jakarta street food, one pan, ten minutes.\n"
    "\n"
    "INGREDIENTS: 2 cups cold day-old jasmine rice; 2 eggs; 2 shallots, sliced; "
    "3 garlic cloves, minced; 2 red chillies, sliced; 1 tsp toasted shrimp paste "
    "(terasi); 1 tbsp kecap manis; 1 tbsp soy sauce; 2 tbsp oil; 1 spring onion, "
    "chopped; salt; cucumber and tomato to serve.\n"
    "\n"
    "STEPS: 1) Heat oil in a wok over high heat; fry both eggs 1 min until the "
    "edges crisp, set aside. 2) Fry shallot, garlic, chilli and terasi 1 min until "
    "fragrant. 3) Add rice; toss on high heat 3 min, pressing it against the wok "
    "for a little char. 4) Stir in kecap manis, soy sauce and a pinch of salt; fry "
    "2 min until smoky and evenly brown. 5) Top with the fried eggs, spring onion, "
    "cucumber and tomato. Serve hot, yolk runny over the rice, with extra chilli "
    "if you like it fiery."
)

assert 1 <= len(RECIPE) <= 1000, f"recipe length {len(RECIPE)} out of gate"
assert RECIPE.strip(), "recipe must not be only whitespace"


def resolve_output_dir():
    """$MAKEFUN_OUTPUT_DIR, else /output, else ./output."""
    import os

    for candidate in (os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output", "./output"):
        if candidate:
            return candidate
    return "./output"


def main():
    import os

    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
