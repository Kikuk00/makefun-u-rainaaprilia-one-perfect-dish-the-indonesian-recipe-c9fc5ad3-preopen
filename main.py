"""One Perfect Dish: Nasi Goreng Kampung.

Builds the entry text for the Indonesian Recipe Bounty: a single
concrete recipe for Java village fried rice, written for a home cook.
The program writes the recipe to ``entry.txt`` inside the output
directory (``$MAKEFUN_OUTPUT_DIR``, falling back to ``/output`` and
then ``./output``) and asserts the gate: 1-1000 characters of UTF-8
text. Standard library only; Python 3.13.
"""

import os
from pathlib import Path

INTRO = (
    "NASI GORENG KAMPUNG — serves 2. Java village fried rice: "
    "day-old rice tossed in a ripping-hot wok with a punchy "
    "shallot-garlic-chilli paste, smoky kecap manis, and a fried egg "
    "with shattering edges and a runny yolk. Ten minutes, one wok."
)

INGREDIENTS = (
    "INGREDIENTS: 2 cups cold day-old jasmine rice; 2 eggs; "
    "2 shallots, sliced; 3 garlic cloves, crushed; 2 red chillies, sliced; "
    "1 tsp terasi (toasted shrimp paste); 1 tbsp kecap manis; "
    "1 tbsp soy sauce; 2 tbsp oil; 1 spring onion, chopped; "
    "a pinch of salt; cucumber and tomato, to serve."
)

STEPS = (
    "STEPS: 1) Heat 1 tbsp oil in a wok on high; fry the eggs 1 min "
    "until the edges crisp, set aside. 2) Add the rest of the oil; "
    "fry shallot, garlic, chilli and terasi 1 min until fragrant. "
    "3) Add the rice; toss on high heat 3 min, pressing it against "
    "the wok for a little char. 4) Stir in kecap manis, soy sauce "
    "and salt; fry 2 min until glossy and smoky brown. 5) Plate up, "
    "crown with the eggs, scatter spring onion, cucumber and tomato. "
    "Serve hot, yolk runny over the rice."
)

# Gate asserts on each section: non-empty, and no stray leading or
# trailing whitespace that would leak into the joined entry text.
assert INTRO and INTRO == INTRO.strip()
assert INGREDIENTS and INGREDIENTS == INGREDIENTS.strip()
assert STEPS and STEPS == STEPS.strip()

ENTRY_TEXT = "\n\n".join([INTRO, INGREDIENTS, STEPS])

# Full-text gate checks: 1-1000 characters, not only whitespace, no
# doubled spaces, and no single line longer than 500 characters, so
# the entry stays a short readable recipe rather than a wall of text.
assert 1 <= len(ENTRY_TEXT) <= 1000
assert ENTRY_TEXT.strip() == ENTRY_TEXT
assert "  " not in ENTRY_TEXT
assert all(len(line) <= 500 for line in ENTRY_TEXT.splitlines())


def resolve_output_dir() -> Path:
    """Return the output dir: $MAKEFUN_OUTPUT_DIR, else /output, else ./output."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if env_dir:
        return Path(env_dir)
    try:
        Path("/output").mkdir(parents=True, exist_ok=True)
        return Path("/output")
    except OSError:
        return Path("./output")


def main() -> None:
    """Write the recipe text (plus a trailing newline) to entry.txt."""
    out_dir = resolve_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY_TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
