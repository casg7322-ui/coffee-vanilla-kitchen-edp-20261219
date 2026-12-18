#!/usr/bin/env python3
"""Write the Kitchen Perfumery entry text to $MAKEFUN_OUTPUT_DIR/entry.txt."""

import os
from pathlib import Path

TEXT = """25.0g Coffee-Vanilla Kitchen EDP (unofficial inspired-by)
About 29ml at 18% scent; 8 public notes only. Cosmetic-grade materials; weigh on a 0.1g kitchen scale; obey any lower supplier skin limit.
Base: vanilla absolute 1.0g, patchouli essential oil 0.6g, cedarwood essential oil 0.4g.
Heart: coffee CO2 extract 0.8g, jasmine absolute 0.6g, orange blossom absolute 0.5g.
Top: pear accord 0.4g, pink pepper essential oil 0.2g.
Perfumer's alcohol (cosmetic ethanol, not rubbing alcohol) 20.5g. Total 25.0g.
1) Tare clean glass; add base, heart, top; swirl 30 seconds.
2) Stir in alcohol; funnel into dark 30ml spray bottle; label with date.
3) Macerate cool/dark 14 days, shake gently daily week 1; cure still 7 more days.
4) Patch-test 1 spray inside elbow, wait 24h; do not use if red/itchy/sore.
Flammable: away from flame, eyes, children. Do not ingest. Not the original.
"""


def main() -> None:
    assert 1 <= len(TEXT) <= 1000
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
