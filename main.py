#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest One-Line Call.

Writes one sentence to /output/entry.txt: an exact SOL/USD price call for
Thursday 10 December 2026, with the single catalyst behind it.

The call (126 characters, inside the 1-160 gate) was set at build time from
the live tape on Wednesday 9 December 2026, ~16:20 Lagos: SOL ~$62.50,
+6% on the day, $3.26B of 24h volume, rebounding ~20% off the $52.10
three-year low and pressing the $63.27 intraday high, with the Federal
Reserve's rate decision due the same evening. The sentence takes the
dovish side of that decision: a cut pulls risk capital back in and the
buying clears the $63.27 resistance that capped the day's rally.

Candidates drafted at build time (all inside the gate); A was picked
because the Fed decision lands tonight, so it is the freshest catalyst,
and it names the exact mechanism (rate cut -> risk buying -> break of a
named resistance level) instead of a vague momentum read:
  A (picked, 126 chars): the Fed-cut breakout call above.
  B (154 chars): SOL ends Thursday at $58.90 on Tuesday's $12.2M ETF
     outflow, the biggest since November, keeping institutions selling
     into the bounce; rejected because the day's +6% tape argues
     against a down call.
  C (113 chars): SOL hits $65.50 Thursday as shorts squeezed by the
     Fed cut chase the breakout; rejected because it names no buyer
     beyond squeezed shorts and no invalidation level as precise as A's.
"""

import os

CALL = (
    "SOL closes Thursday at $64.80 as the Fed's rate cut unleashes risk "
    "buying that clears $63.27 resistance, invalid below $60.50."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = CALL.strip()
    if not 1 <= len(text) <= 160:
        raise SystemExit(f"call is {len(text)} chars, outside the 1-160 gate")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
