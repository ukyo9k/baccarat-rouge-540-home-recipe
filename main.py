#!/usr/bin/env python3
"""Write the Baccarat Rouge 540 home recipe to /output/entry.txt.

Deterministic and dependency-free: the recipe text lives in this file,
and the program only writes it out, creating /output if needed.
"""

import os

RECIPE = """BR540 at home - an inspired-by blend, not the commercial formula.

From a DIY perfumery supplier: saffron oil, jasmine absolute, amberwood oil, ambergris accord, fir balsam, cedarwood oil, ambroxan 10%, oakmoss 10%, ethyl maltol 10% (sugar-cane note), plus DPG and perfumer's alcohol.

Concentrate (10 ml) in an amber bottle, in this order (20 drops = 1 ml): saffron 8 drops, jasmine 12, amberwood 20, ambergris 12, fir balsam 16, cedarwood 12, ambroxan 10% 20, oakmoss 10% 8, ethyl maltol 10% 12. 120 drops = 6 ml; top up to 10 ml with DPG and swirl.

Dilute: add the concentrate to 40 ml perfumer's alcohol in a 50 ml spray bottle (20%, eau de parfum).

Macerate 3 weeks, cool and dark, shaking daily in week 1. Ready when the alcohol edge fades and the warm saffron-amber comes forward; filter if cloudy.

Wear: 2 sprays on wrists and neck. Store cool and dark; use within 12 months. Patch-test first: oakmoss can sensitise."""

def main():
    # The gate allows 1-1000 characters; refuse to write an invalid entry.
    assert 1 <= len(RECIPE) <= 1000, f"recipe is {len(RECIPE)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)

if __name__ == "__main__":
    main()
