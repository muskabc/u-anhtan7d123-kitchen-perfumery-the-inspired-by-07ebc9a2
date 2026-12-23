#!/usr/bin/env python3
"""Write a concise DIY Santal 33-inspired fragrance formula to entry.txt."""

import os
import sys

FORMULA = """Santal-inspired EDP - 10.00 g concentrate
Top: cardamom EO 0.30 g; violet leaf absolute 10% in DPG 0.40 g.
Heart: orris butter 10% in DPG 0.80 g; cypriol/papyrus EO 0.30 g; Atlas cedarwood EO 1.00 g.
Base: sandalwood EO 3.00 g; Polysantol 1.50 g; Ebanol 0.90 g; Iso E Super 0.80 g; ambroxan 10% in ethanol 0.50 g; isobutyl quinoline 10% in DPG (leather) 0.30 g; Galaxolide 50% in DPG 0.20 g.
Check: 0.70 + 2.10 + 7.20 = 10.00 g. Creamy sandalwood leads; cardamom/violet lift, iris softens, cypriol/cedar/quinoline add dry smoke-leather.
Dilution: stir into 40.00 g perfumer's alcohol = 50.00 g at 20% EDP.
Method: weigh base-to-top in glass, swirl clear, add alcohol, seal. Macerate dark/cool 14 days, shake daily week 1; chill 2 h, paper-filter, bottle, rest 7 days.
Safety: patch-test 1 drop on inner elbow; wait 24-48 h. If burning/redness, wash off; do not wear. Flammable; keep from eyes, broken skin and children. Check supplier IFRA limits before scaling.
"""


def main() -> int:
    # Optional override for local testing: first argument or ENTRY_OUTPUT env var.
    output_path = (
        sys.argv[1]
        if len(sys.argv) > 1
        else os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    )
    directory = os.path.dirname(os.path.abspath(output_path))
    try:
        os.makedirs(directory, exist_ok=True)
    except OSError:
        pass
    try:
        with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(FORMULA)
        try:
            os.chmod(output_path, 0o644)
        except OSError:
            pass
    except OSError:
        # Best effort: if the default location is not writable and no
        # explicit path was given, fall back to ./entry.txt.
        if len(sys.argv) > 1 or os.environ.get("ENTRY_OUTPUT"):
            raise
        with open("entry.txt", "w", encoding="utf-8", newline="\n") as handle:
            handle.write(FORMULA)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
