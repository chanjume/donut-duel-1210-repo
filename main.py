#!/usr/bin/env python3
"""Donut Duel: Recipes Go Head to Head — make.fun entry.

Writes one complete donut recipe to /output/entry.txt: a brown-butter
brioche donut with a vanilla-bean glaze. Exact ingredient amounts, a
step-by-step method with times and temperatures, and a glaze, written
so a beginner can cook from it.
"""

import os

RECIPE = (
    "Brown-Butter Brioche Donuts with Vanilla-Bean Glaze (makes 12). "
    "Dough: 500g bread flour, 75g sugar, 10g instant yeast, 10g fine salt, "
    "3 large eggs, 180ml warm whole milk (38C), 80g brown butter, cooled. "
    "Glaze: 200g powdered sugar, 60ml whole milk, seeds of 1 vanilla bean, "
    "pinch of salt. Mix flour, sugar, yeast, salt; add eggs and milk, knead "
    "8 minutes until smooth; knead in brown butter 3 minutes until glossy. "
    "Proof 1 hour until doubled. Roll to 1.5cm, cut 8cm rings, proof "
    "30 minutes until puffy. Fry in neutral oil at 175C, 90 seconds per "
    "side, until deep golden; drain 2 minutes. Whisk glaze until it "
    "ribbons; dip warm donuts, set 10 minutes. Crisp outside, custardy "
    "inside, with nutty brown butter under the vanilla glaze."
)


def main() -> None:
    text = RECIPE.strip()
    # Gate: 1-1000 characters of UTF-8 text, not only whitespace.
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} out of range"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    # One trailing newline: the gate counts characters, and 730 + 1 is
    # still well inside the 1-1000 window.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
