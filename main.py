"""Write a beginner perfume recipe inspired by Black Opium's public notes."""

import os

ENTRY = """Midnight Coffee Vanilla, inspired by Black Opium's public notes (not the original). Makes 30 g, about 20% strength.

Weigh on a 0.01 g scale into a clean glass bottle:
24.0 g perfumer's alcohol (or 190-proof vodka)
1.8 g vanilla absolute, 10% dilution
1.2 g coffee CO2 extract
0.9 g jasmine absolute, 10%
0.6 g orange blossom absolute, 10%
0.5 g pear accord fragrance oil
0.4 g patchouli essential oil
0.3 g cedarwood essential oil
0.3 g pink pepper essential oil

Mix in order: patchouli, cedar, vanilla, coffee (warm base); jasmine, orange blossom (white-flower heart); pear, pink pepper (bright top). Add alcohol, cap, swirl gently until clear.

Macerate 2 weeks in a dark cupboard, swirling daily in week 1; cure 1 week untouched. If cloudy, chill overnight and strain through a coffee filter into a spray bottle. Label date and ingredients.

Safety: patch-test on inner elbow, wait 24 hours; stop if red or itchy. Flammable: keep from flames, eyes and children. Follow supplier skin limits.
"""


def main() -> None:
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    # Read the file back and fail loudly if it breaks the entry gate.
    with open(output_path, encoding="utf-8") as handle:
        written = handle.read()
    if written != ENTRY or not 1 <= len(written) <= 1000 or not written.strip():
        raise SystemExit(f"entry.txt failed verification: {len(written)} chars")


if __name__ == "__main__":
    main()
