"""Write the Kitchen Perfumery inspired-by recipe entry to the output path.

The blend is built only from the publicly listed notes of La Vie Est Belle,
arranged the way a beginner can actually weigh them on a kitchen scale:
a bright fruity top, a powdery floral heart, and a sweet gourmand base.
It is an original inspired-by recipe, not the proprietary formula.
"""

import os
from pathlib import Path

# Notes structure, lightest to heaviest:
# - Top (blackcurrant, pear): the first sparkling impression, added last
#   during mixing so the fruit does not get buried under the base.
# - Heart (iris, jasmine, orange blossom): iris gives the powdery signature,
#   jasmine and orange blossom keep it floral instead of dusty.
# - Base (praline, vanilla, patchouli, tonka bean): the warm, sweet dry-down
#   that lingers on skin; patchouli is kept small so it grounds the praline
#   without turning the whole blend earthy.
# The grams add up to exactly 30 g with the carrier, so every ingredient is
# a round, weighable amount and the batch fits a small vial.
# Revision: filler wording was trimmed so the recipe fits the 800-character
# limit, while every gram amount, mixing step, and the patch-test note stayed
# exactly as first drafted.
ENTRY = """Inspired-by La Vie Est Belle — sweet iris-praline, kitchen edition (~30 g)
Top: blackcurrant 1.5 g, pear 1.5 g
Heart: iris 3 g, jasmine 2 g, orange blossom 1.5 g
Base: praline 4 g, vanilla 3 g, patchouli 1.5 g, tonka bean 2 g
Carrier: perfumer's alcohol 10 g (or fractionated coconut oil, roll-on)
1. Weigh base into a clean glass vial; stir until praline and vanilla melt.
2. Add heart, swirl 30 seconds; add top last so fruit stays bright.
3. Top up with carrier, cap, shake gently.
4. Macerate in dark cupboard 7–14 days, shaking daily; iris softens, praline rounds.
5. Rest 24 hours, then bottle.
Safety: patch-test a drop on your inner elbow, wait 24 hours before wearing, stop if it itches or reddens. Original inspired-by blend from public notes, not the proprietary formula."""


def output_path() -> Path:
    explicit = os.environ.get("OUTPUT_PATH")
    if explicit:
        return Path(explicit)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return Path(output_dir) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    # Bytes, exactly as written above: no trailing newline is appended.
    path.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
