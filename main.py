#!/usr/bin/env python3
"""Write the make.fun entry text to /output/entry.txt."""
import pathlib

ENTRY = 'Blue Hour (original inspired-by blend, not Chanel), 30g total. In a clean glass bottle stir 26.0g perfumer’s alcohol. Add base first: cedarwood 0.8g, sandalwood 0.7g, incense 0.2g. Then heart: grapefruit 0.9g, ginger 0.5g. Then top: lemon 0.6g, mint 0.3g. Cap, shake gently, macerate 14 days in a cool dark cupboard, shaking daily; rest 2 days before use. Safety: patch-test one dab on the inner elbow and wait 24 hours; stop if irritated. Flammable — keep from flame and eyes; citrus can sensitise skin in sun, so wear on covered skin or in the evening.'

def main() -> None:
    out = pathlib.Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
