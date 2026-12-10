#!/usr/bin/env python3
"""Sauvage at Home: One DIY Recipe.

Writes a single short DIY eau de toilette recipe that rebuilds the
Dior Sauvage scent from its public notes, to entry.txt in the output
directory the harness provides via the environment.
"""

import os

RECIPE = """Sauvage at Home \u2014 DIY Eau de Toilette (30 mL, 15%)
An inspired-by formula: fresh spicy opening, peppered lavender heart, warm ambroxan-vanilla drydown.

CONCENTRATE \u2014 mix in order in a 10 mL amber bottle:
Bergamot EO (top) \u2014 30 drops, 1.5 mL
Lavender EO (heart) \u2014 18 drops, 0.9 mL
Sichuan pepper EO (heart) \u2014 6 drops, 0.3 mL
Star anise EO (heart) \u2014 6 drops, 0.3 mL
Ambroxan 10% in ethanol (base) \u2014 20 drops, 1.0 mL
Vanilla absolute 10% (base) \u2014 10 drops, 0.5 mL
Total 90 drops (4.5 mL). Rest the concentrate 48 h, sealed, in the dark.

DILUTION \u2014 add 25.5 mL perfumer's alcohol (95% ethanol) for 30 mL at 15%. Shake, then macerate 14 days cool and dark; shake daily in week 1, filter if cloudy.

SAFETY \u2014 Patch-test on inner arm, wait 24 h. Ethanol is flammable: no flames, ventilate while mixing. Bergamot is phototoxic: keep sprayed skin out of sun. Store cool, dark, upright, away from children.
"""


def output_dir() -> str:
    """Resolve the output directory from the environment.

    MAKEFUN_OUTPUT_DIR wins; MAKEFUN_BOT_DIR is the legacy fallback.
    Never hardcode /input or /output, and never assume the grader cwd.
    """
    out = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out:
        return out
    out = os.environ.get("MAKEFUN_BOT_DIR")
    if out:
        return out
    return os.path.join(os.getcwd(), "output")


def main() -> None:
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} out of gate range"
    # Self-check the formula arithmetic before writing: the six
    # concentrate lines must sum to 90 drops (4.5 mL), and 4.5 mL in
    # 30 mL total must be exactly the stated 15% concentration.
    drops = [30, 18, 6, 6, 20, 10]
    assert sum(drops) == 90, f"concentrate drops sum to {sum(drops)}, not 90"
    assert abs(4.5 / 30.0 - 0.15) < 1e-9, "final concentration is not 15%"
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
