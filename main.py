"""Write one short Libre-inspired kitchen perfume recipe to /output/entry.txt."""

import os

RECIPE = """Libre-Inspired Kitchen Perfume (one 30 g bottle)
An original beginner blend, not the proprietary formula. Weigh with a 0.01 g scale:
Top: lavender oil 0.60 g, mandarin oil 0.45 g, blackcurrant bud absolute 0.15 g, petitgrain oil 0.30 g.
Heart: lavender oil 0.45 g, orange blossom absolute 0.60 g, jasmine absolute 0.45 g.
Base: musk accord 0.60 g, vanilla absolute 0.45 g, cedarwood oil 0.30 g, ambergris accord 0.15 g.
Carrier: perfumer's alcohol 25.50 g. Total 30.00 g.
Mix: add base, heart, then top to a 30 ml spray bottle; pour in the alcohol, cap and shake 1 minute. Macerate in a dark cupboard 14 days, shaking once a day for the first week, then rest 2 days before spraying.
Patch test: dab a little inside one elbow and wait 24 hours; do not use it if it itches, burns or reddens.
"""


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(RECIPE, end="")


if __name__ == "__main__":
    main()
