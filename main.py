#!/usr/bin/env python3
"""Kitchen Perfumery — original inspired-by recipe, in grams.

Gate: /output/entry.txt, UTF-8, 1-800 characters.
Built backwards like a perfumer: base woods and incense first,
ginger/grapefruit heart, lemon/mint top. Weights sum to 30.0g
(26.0g alcohol + 4.0g oils). Explicitly not Chanel, with a
patch-test, flammability and citrus-in-sun safety note.
"""
import pathlib

ENTRY = (
    "Blue Hour (original inspired-by blend, not Chanel), 30g total. "
    "In a clean glass bottle stir 26.0g perfumer\u2019s alcohol. "
    "Add base first: cedarwood 0.8g, sandalwood 0.7g, incense 0.2g. "
    "Then heart: grapefruit 0.9g, ginger 0.5g. Then top: lemon 0.6g, mint 0.3g. "
    "Cap, shake gently, macerate 14 days in a cool dark cupboard, shaking daily; "
    "rest 2 days before use. "
    "Safety: patch-test one dab on the inner elbow and wait 24 hours; stop if irritated. "
    "Flammable \u2014 keep from flame and eyes; citrus can sensitise skin in sun, "
    "so wear on covered skin or in the evening."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 800 and ENTRY.strip(), "gate: 1-800 chars"
    assert abs((26.0 + 0.8 + 0.7 + 0.2 + 0.9 + 0.5 + 0.6 + 0.3) - 30.0) < 1e-9
    out = pathlib.Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
