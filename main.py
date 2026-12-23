#!/usr/bin/env python3
"""Write the inspired-by Santal 33 formula to /output/entry.txt.

A concise DIY formula on a 10 g concentrate: cardamom, violet leaf and
bergamot up top; orris, Hedione and papyrus in the heart; sandalwood
leading cedar, Iso E Super, ambroxan and a whisper of leather in the
base. Dilution, mixing, maceration and a patch-test note included,
inside the 1000-character gate.
"""

import os

MESSAGE = (
    "Santal-33-inspired, 10 g concentrate. "
    "TOP: cardamom EO 0.6 g, bergamot EO 0.5 g, violet leaf absolute 0.15 g. "
    "HEART: orris butter (10% in alcohol) 0.8 g, Hedione 1.2 g, papyrus EO 0.4 g. "
    "BASE: sandalwood EO (Santalum album) 3.0 g, Atlas cedar EO 1.0 g, "
    "Iso E Super 1.5 g, ambroxan 0.5 g, leather accord (birch tar, 1% dilution) 0.35 g. "
    "Sandalwood leads; ambroxan + Iso E give the airy, skin-like drydown, "
    "cardamom the green sparkle, leather just a shadow. "
    "Dilute 20%: 10 g concentrate + 40 g perfumer's alcohol (96% ethanol). "
    "Mix base, then heart, then top in glass; stir, seal in amber bottle. "
    "Macerate 4 weeks dark and cool, shake weekly; chill 24 h, coffee-filter, rest 1 week. "
    "Too sharp? Rest another week before touching it; too flat, +0.1 g cardamom next batch. "
    "Safety: patch-test inner elbow 24 h before wearing; keep cardamom/violet at these "
    "levels (sensitisers); not on broken skin, children or in pregnancy; flammable."
)


def main() -> None:
    assert 1 <= len(MESSAGE) <= 1000, "formula must fit the character gate"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(MESSAGE + "\n")


if __name__ == "__main__":
    main()
