#!/usr/bin/env python3
"""Bitcoin Next Friday: One Number, One Reason — make.fun entry.

Selection process (V2.1, logged in bitcoin-next-friday-candidates.md):
grounded the call first (BTC ~$47,600 on 13/12/2026 after the Dec. 10
CPI/hawkish-Fed drop, nine-week slide, Fear & Greed 7, negative funding;
next Friday 18/12 is quarterly quad-witching, the last full-liquidity
Friday before Christmas), generated 9 candidates across 8 different
tricks, ran pairwise elimination under the strategist-judge criteria
(verifiable number + one specific mechanism beats range/direction/hype),
polished the top 2 into 3 variants each, and stress-tested the winner
against 3 decent common-motif baselines (won 3/3). The surviving line
pins price just under the big round strike: expiry hedging holds it
there while crowded shorts cover into thin holiday liquidity. Gate:
one line, 135/160 chars, exactly one USD price.
"""

import os

ENTRY = (
    "BTC $49,860 next Friday — Dec. 18 quad-witching pins it under the "
    "big round strike as crowded shorts cover into thin holiday liquidity."
)


def main() -> None:
    assert "\n" not in ENTRY
    assert len(ENTRY) <= 160, len(ENTRY)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    print(ENTRY)
    print(f"({len(ENTRY)} chars) -> {path}")


if __name__ == "__main__":
    main()
