"""Midnight Pantry Rescue Recipe Card entry.

Writes one deterministic recipe card to /output/entry.txt (or ./output
when /output is absent, for local runs).
"""

from pathlib import Path

CARD = """Midnight Peanut-Chilli Noodles, Crispy Egg (1 bowl, 10 min)
Need: 85g instant noodles, 80g frozen peas, 1 egg, 1 tbsp oil.
Sauce: 2 tbsp peanut butter, 1 tbsp soy sauce, 2 tsp vinegar, 1 tsp sugar, 1/2 tsp chilli flakes, 1 grated garlic clove.
1. Whisk the sauce in your eating bowl; it will be thick.
2. Boil the noodles; add peas for the last 2 min. Drain when just tender, saving 60ml cooking water.
3. Meanwhile fry the egg in hot oil 2-3 min, spooning oil over the white, until edges crisp and yolk stays runny.
4. Whisk the saved water into the sauce until glossy and pourable. Add noodles and peas; toss 30 seconds until coated and shining.
5. Top with the egg, break the yolk over the noodles, eat now: rich peanut, salty soy, sharp vinegar, warm chilli.
Pro tip: add the water 1 tbsp at a time, stopping when the sauce ribbons off the spoon. All at once thins it; gradual keeps it clinging instead of pooling.
"""


def main() -> None:
    out = Path("/output") if Path("/output").is_dir() else Path("output")
    out.mkdir(parents=True, exist_ok=True)
    # Clean only the contents; never remove the output folder itself.
    for child in out.iterdir():
        if child.is_file():
            child.unlink()
    (out / "entry.txt").write_text(CARD, encoding="utf-8")


if __name__ == "__main__":
    main()
