#!/usr/bin/env python3
"""Midnight Miso-Peanut Toast — entry for
u-carbon-forge-the-midnight-toast-recipe-contest-561c0226.

The program writes one short toast recipe to /output/entry.txt: one slice
of bread, four ordinary pantry ingredients (white miso, crunchy peanut
butter, honey, flaky sea salt), and the steps to make it in four minutes
with one spoon and no cooking.

The recipe text is pinned below with its exact byte count and sha256, and
the program verifies both before it writes anything, so a changed output
can never slip through silently. The output is fully deterministic: the
same bytes on every run, in any order, on any machine.
"""

import hashlib
import os
import sys

RECIPE = (
    "Midnight Miso-Peanut Toast. One thick slice of white bread, toasted "
    "dark gold. Stir 1 teaspoon of white miso into 1 tablespoon of crunchy "
    "peanut butter, then spread it thick, edge to edge. Drizzle 1 teaspoon "
    "of honey over the top and finish with a pinch of flaky sea salt. "
    "Nutty, salty, deeply savoury, with honey smoothing the edges - like "
    "satay sauce met breakfast and decided to stay. Four minutes, one "
    "spoon, no cooking."
)

# Pinned expected output, verified before writing (see main).
EXPECTED_BYTES = 424
EXPECTED_SHA256 = "04f409be1e3e6d24147bc2295e5562a0ba51f16e43e16a0a9642e62ea29d9525"

# The competition gate: /output/entry.txt must be UTF-8 text of 1 to 600
# characters, not only white space.
GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 600

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    data = RECIPE.encode("utf-8")

    if len(data) != EXPECTED_BYTES:
        print(
            f"refusing to write: recipe is {len(data)} bytes, "
            f"expected {EXPECTED_BYTES}",
            file=sys.stderr,
        )
        return 1
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        print("refusing to write: recipe sha256 does not match pinned value",
              file=sys.stderr)
        return 1

    text = data.decode("utf-8")
    if not GATE_MIN_CHARS <= len(text) <= GATE_MAX_CHARS:
        print(
            f"refusing to write: recipe is {len(text)} characters, "
            f"gate allows {GATE_MIN_CHARS}-{GATE_MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    if not text.strip():
        print("refusing to write: recipe is only white space", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)

    print(f"wrote {OUTPUT_PATH} ({len(data)} bytes, sha256 {EXPECTED_SHA256[:12]}...)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
