"""Baccarat Rouge 540: Write the Home Recipe (make.fun).

Writes one original inspired-by DIY recipe to /output/entry.txt.
Pure stdlib, no network, no secrets.
"""

from pathlib import Path

RECIPE = (
    "Rouge at Home: Saffron, Amber & Balsam\n"
    "You need: perfumer's alcohol, a 15 ml amber glass bottle, and from a perfumery supplier: "
    "saffron, jasmine absolute, amberwood, ambergris tincture 3%, fir balsam absolute, "
    "cedarwood, sugar-cane absolute, ambroxan 10%, oakmoss absolute 10%.\n"
    "Blend the concentrate in this order, drops into the bottle: ambroxan 8, amberwood 8, "
    "ambergris tincture 6, fir balsam 5, jasmine absolute 5, cedarwood 4, saffron infusion 6, "
    "sugar-cane absolute 4, oakmoss absolute 3. "
    "(Saffron infusion: 0.1 g saffron threads in 10 ml alcohol, 24 hours.)\n"
    "Top up to 15 ml with perfumer's alcohol, about 16% strength. Cap, shake, and macerate "
    "4 weeks in a cool dark place, shaking twice a week. Chill 48 hours, filter through a coffee filter.\n"
    "Wear: 2 sprays on pulse points, never rub. It has settled when the alcohol sharpness is gone "
    "and the warm amber-sugar drydown lasts 8 hours on skin. Store cool and dark; use within 12 months."
)


def main() -> None:
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    # Clear only the contents of /output, never the folder itself.
    for child in out_dir.iterdir():
        if child.is_file() or child.is_symlink():
            child.unlink()
    (out_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
