#!/usr/bin/env python3
"""Write a concise DIY Santal 33-inspired fragrance formula to entry.txt."""

import os
import sys

# Ingredient weights in grams. Potent materials are pre-diluted so a home
# perfumer can weigh them reliably on a 0.01 g scale; Ebanol is kept low
# because a little reads as creamy sandalwood and more turns harsh.
LAYERS = (
    (
        "Top",
        (("cardamom EO", 0.25), ("violet leaf abs. 10% in DPG", 0.45)),
    ),
    (
        "Heart",
        (
            ("orris butter 10% in DPG", 0.90),
            ("cypriol/papyrus EO", 0.35),
            ("Atlas cedar EO", 1.10),
        ),
    ),
    (
        "Base",
        (
            ("sandalwood EO", 2.80),
            ("Polysantol", 1.40),
            ("Ebanol", 0.60),
            ("Iso E Super", 1.00),
            ("ambroxan 10% in EtOH", 0.50),
            ("isobutyl quinoline 10% DPG (leather)", 0.25),
            ("Galaxolide 50% DPG", 0.40),
        ),
    ),
)

CONCENTRATE_G = 10.00
ALCOHOL_G = 40.00


def _layer_line(name, items):
    listed = "; ".join(f"{label} {grams:.2f} g" for label, grams in items)
    return f"{name}: {listed}."


def build_formula():
    """Assemble the entry text, deriving every subtotal from LAYERS."""
    subtotals = [sum(grams for _label, grams in items) for _name, items in LAYERS]
    total = sum(subtotals)
    if abs(total - CONCENTRATE_G) > 1e-9:
        raise ValueError(f"layers total {total:.2f} g, expected {CONCENTRATE_G:.2f} g")
    finished = total + ALCOHOL_G
    strength = round(100 * total / finished)
    lines = [f"Santal-inspired EDP - {total:.2f} g concentrate"]
    lines.extend(_layer_line(name, items) for name, items in LAYERS)
    lines.append(
        "Check: "
        + " + ".join(f"{subtotal:.2f}" for subtotal in subtotals)
        + f" = {total:.2f} g. Creamy sandalwood leads; green-spiced"
        " cardamom/violet, powdery orris, smoky-leathery cypriol/cedar/quinoline."
    )
    lines.append(
        f"Dilution: add {ALCOHOL_G:.2f} g perfumer's alcohol"
        f" = {finished:.2f} g ({strength}% EDP)."
    )
    lines.append(
        "Method: tare glass on 0.01 g scale; weigh base-to-top, warm orris till"
        " it flows. Swirl clear, add alcohol, seal; macerate dark/cool 21 days,"
        " shake daily week 1. Chill 2 h, filter, bottle, rest 7 days."
    )
    lines.append(
        "Safety: patch-test 1 drop, inner elbow uncovered; check 24/48 h. Wash"
        " off (soap/water); don't wear if itch/burn/redness. Flammable; avoid"
        " eyes/broken skin/children; check supplier IFRA limits."
    )
    return "\n".join(lines) + "\n"


FORMULA = build_formula()


def main() -> int:
    if not 1 <= len(FORMULA) <= 1000:
        raise ValueError(f"entry is {len(FORMULA)} characters; limit is 1000")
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
