"""Mahogany Teakwood-inspired kitchen candle recipe.

Writes one short, original DIY scented-candle recipe to /output/entry.txt.
The recipe is a fixed text: it is deterministic by construction, so every
run produces byte-identical output.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

RECIPE = """Mahogany Teakwood-Inspired Kitchen Candle

You need: 200 g soy wax, 18 g fragrance oil (8 g rich mahogany, 5 g black teakwood, 3 g dark oak, 2 g frosted lavender), one ECO 10 cotton wick, and a clean 250 ml jar.

1. Melt the wax in a double boiler to 85 C, stirring gently until fully liquid.
2. Take it off the heat and let it cool to 60 C.
3. Stir in the fragrance oil for 2 minutes so the scent binds to the wax.
4. Fix the wick centred in the jar, then pour the wax in slowly.
5. Leave it to set undisturbed for 4 hours, then trim the wick to 6 mm.
6. Cure for 2 weeks before the first burn for the fullest scent throw.

Safety: never leave a burning candle unattended, and keep it clear of curtains, pets and children."""


def main():
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    text = RECIPE.strip() + "\n"
    # The house gate needs 1 to 1000 characters of UTF-8 text.
    if not 1 <= len(text) <= 1000:
        raise SystemExit(f"recipe is {len(text)} characters, outside 1-1000")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
