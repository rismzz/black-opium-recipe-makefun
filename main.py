#!/usr/bin/env python3
"""Kitchen Perfumery: an original Black Opium inspired-by recipe.

Built only from its publicly known notes (pear, pink pepper and orange
blossom; coffee and jasmine; bitter almond, vanilla, patchouli and
cedar) - an inspired-by home blend, not YSL's formula.
program/v1 gate: UTF-8 text of 1 to 1000 characters.
Deterministic, stdlib only, no network, no randomness.
"""

import os

TITLE = "MIDNIGHT ESPRESSO - Black Opium inspired-by EdP, 30 g."
YOU_NEED = (
    "Need: 0.01 g scale, amber bottle, pipettes, cosmetic-grade oils, "
    "perfumer's alcohol 95%, filter, spray bottle."
)
CONCENTRATE = (
    "Concentrate 6.0 g (grams): coffee absolute 1.20, vanilla absolute 1.10, "
    "jasmine absolute 0.70, orange blossom 0.60, patchouli 0.55, "
    "cedarwood 0.50, pear accord 0.50, ethyl vanillin 0.30, "
    "pink pepper 0.25, bitter almond 0.20, star anise 0.10."
)
METHOD = (
    "Method: weigh base first (vanilla, vanillin, patchouli, cedar), then "
    "coffee, jasmine, orange blossom, almond, anise; pear + pink pepper "
    "last. Swirl, never shake. Rest 7 days cool/dark, swirl daily. Add "
    "24.0 g alcohol (20% EdP), macerate 2-3 weeks, chill overnight, "
    "filter; cure 1 week."
)
RESULT = (
    "Smells: pear-pink pepper sparkle, white flowers, dark coffee-vanilla "
    "over patchouli-cedar. Wear 1-2 sprays."
)
SAFETY = (
    "Safety: patch-test inner elbow 24-48 h; stop if itchy/red. Obey "
    "supplier IFRA skin limits (dilute more if lower); avoid eyes/broken "
    "skin; flammable; store cool/dark."
)

RECIPE = "\n".join([TITLE, YOU_NEED, CONCENTRATE, METHOD, RESULT, SAFETY])

assert 1 <= len(RECIPE) <= 1000, f"recipe is {len(RECIPE)} chars"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
