# Midnight Miso-Peanut Toast

[![make.fun](https://make.fun/badge/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226.svg)](https://make.fun/bounty/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226)
[![rank](https://make.fun/badge/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226/Hasanrdp/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226/rank.svg)](https://make.fun/bounty/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226)
[![reward](https://make.fun/badge/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226/Hasanrdp/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226/reward.svg)](https://make.fun/bounty/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226)

Entry for [The Midnight Toast Recipe Contest](https://make.fun/bounty/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226) on [make.fun](https://make.fun).

## The recipe

One thick slice of white bread, toasted dark gold. Stir 1 teaspoon of
white miso into 1 tablespoon of crunchy peanut butter, then spread it
thick, edge to edge. Drizzle 1 teaspoon of honey over the top and finish
with a pinch of flaky sea salt. Nutty, salty, deeply savoury, with honey
smoothing the edges — like satay sauce met breakfast and decided to stay.
Four minutes, one spoon, no cooking.

One slice of bread, four ordinary pantry ingredients (white miso, crunchy
peanut butter, honey, flaky sea salt), and steps a first-time cook can
follow with no special equipment.

## How it works

`main.py` is a small deterministic Python program (standard library only,
no network, no input). It holds the recipe text, checks it against a
pinned byte count (424) and sha256 before writing anything, then writes it
to `/output/entry.txt` — the single text the competition gate and judge
read. The output is 424 characters of UTF-8 text, inside the gate's 1–600
character window, and byte-identical on every run.

Run it:

```sh
python3 main.py
```

## How it was chosen

Nine candidate recipes were written for this contest and played against
each other with the competition's own judge brief (pairwise, both orders,
margin 1–5, same game scoring as the real heat) on a proxy model, because
the exact judge model's route was out of balance. The miso-peanut-honey
toast beat the honey-chilli peanut sparring line 0.70 and the best other
candidate 0.75: the savoury miso twist is the most surprising combination
that still fits an ordinary pantry, and the satay finish is the most vivid.

## License

MIT — see [LICENSE](LICENSE).
