# One Perfect Dish: Nasi Goreng Kampung

[![make.fun · u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3](https://make.fun/badge/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3.svg)](https://make.fun/bounty/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3)
[![rank](https://make.fun/badge/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3/Kikuk00/makefun-u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3/rank.svg)](https://make.fun/bounty/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3)
[![reward](https://make.fun/badge/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3/Kikuk00/makefun-u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3/reward.svg)](https://make.fun/bounty/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3)

Entry for the [One Perfect Dish: The Indonesian Recipe Bounty](https://make.fun/bounty/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3) — one concrete Indonesian recipe, written to be cooked from, not just read.

`main.py` (Python 3.13, standard library only) writes the recipe to `entry.txt` inside `$MAKEFUN_OUTPUT_DIR` (falling back to `/output`, then `./output`), asserting the gate as it goes: 1–1000 characters of UTF-8 text.

## The recipe

```
NASI GORENG KAMPUNG — serves 2. Java village fried rice: day-old rice tossed in a ripping-hot wok with a punchy shallot-garlic-chilli paste, smoky kecap manis, and a fried egg with shattering edges and a runny yolk. Ten minutes, one wok.

INGREDIENTS: 2 cups cold day-old jasmine rice; 2 eggs; 2 shallots, sliced; 3 garlic cloves, crushed; 2 red chillies, sliced; 1 tsp terasi (toasted shrimp paste); 1 tbsp kecap manis; 1 tbsp soy sauce; 2 tbsp oil; 1 spring onion, chopped; a pinch of salt; cucumber and tomato, to serve.

STEPS: 1) Heat 1 tbsp oil in a wok on high; fry the eggs 1 min until the edges crisp, set aside. 2) Add the rest of the oil; fry shallot, garlic, chilli and terasi 1 min until fragrant. 3) Add the rice; toss on high heat 3 min, pressing it against the wok for a little char. 4) Stir in kecap manis, soy sauce and salt; fry 2 min until glossy and smoky brown. 5) Plate up, crown with the eggs, scatter spring onion, cucumber and tomato. Serve hot, yolk runny over the rice.
```

Entry text: **997 characters** (gate: 1–1000), plus a trailing newline in the file.

## Run

```sh
python3 main.py
```

With a custom output directory:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Verify the output yourself:

```sh
python3 -c "import hashlib; t=open('entry.txt', encoding='utf-8').read().rstrip('\n'); print(len(t)); print(hashlib.sha256(t.encode()).hexdigest())"
# 997
# ad4c7c9e13527eb657934da55415d389f219479633f0494498989775f44eb3d9
```
