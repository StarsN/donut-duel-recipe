"""Donut Duel: The 1 kg High-Protein Recipe.

Writes one complete donut recipe for 1 kg of high-protein flour to
``<MAKEFUN_OUTPUT_DIR>/entry.txt`` (default ``/output``), the text the
judge compares pairwise.

Standard library only, no network, no randomness, no wall-clock use:
two runs on the same machine produce byte-identical output.
"""

import os
import sys

RECIPE = """1 kg High-Protein Donuts (makes 24 soft rings)

1000 g high-protein flour, 10 g instant yeast, 100 g sugar, 18 g salt, 2 eggs (100 g), 500 ml milk, 80 g soft butter.

1. Warm milk to 38°C; stir in yeast and 1 tbsp sugar. Rest 10 min until foamy.
2. Mix flour, sugar, salt. Add milk mix and eggs; rest 20 min. Knead 8 min. Work in butter; knead 10 min until smooth and stretchy.
3. Cover; proof 60-90 min at 26°C until doubled.
4. Roll 1.5 cm thick; cut 9 cm rings. Proof 30-40 min until puffy (poke springs back slowly).
5. Fry in oil at 175°C, 60-90 sec per side, until golden. Drain 2 min.

Toppings: Vanilla glaze - 200 g icing sugar + 3 tbsp milk + 1 tsp vanilla; dip warm donuts. Cinnamon sugar - toss warm donuts in 100 g sugar + 2 tsp cinnamon.

Tips: 1) Keep oil at 175-180°C - cooler oil makes greasy donuts. 2) Rest dough 20 min before kneading so strong flour hydrates; don't over-proof or rings collapse. 3) Fry 3-4 at a time; cool on a rack and store airtight to stay soft."""

# The gate requires 1-1000 characters of UTF-8 text, not only whitespace.
MIN_CHARS = 1
MAX_CHARS = 1000


def main() -> int:
    text = RECIPE.strip() + "\n"
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        print(
            "entry text is %d characters, outside the %d-%d gate"
            % (len(text), MIN_CHARS, MAX_CHARS),
            file=sys.stderr,
        )
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print("wrote %s (%d characters, %d bytes)" % (path, len(text), len(text.encode("utf-8"))))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
