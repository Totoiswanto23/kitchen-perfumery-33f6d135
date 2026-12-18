"""Emit a beginner DIY perfume recipe inspired by Black Opium's public notes.

One text, at most 1000 characters: grams per ingredient for a small 50g
batch, plain mixing steps, maceration time and patch-test safety. The
program checks the character limit and that all eight public notes are
named before writing ``entry.txt`` to the output directory.
"""

import os
from pathlib import Path

MAX_CHARS = 1000

ENTRY = """Kitchen Black - beginner perfume inspired by Black Opium's public notes, not an exact dupe. 50g batch (~60ml), 20% strength; weigh on a 0.1g scale.
Base: vanilla absolute 2.5g, patchouli oil 1.0g, cedarwood oil 1.0g.
Heart: black coffee absolute/CO2 1.5g, jasmine absolute 1.5g, orange blossom absolute 1.0g.
Top: pear accord 1.0g, pink pepper oil 0.5g.
Carrier: perfumer's alcohol (95% ethanol) 40.0g.
Mix: Warm beaker in warm, not hot, water so thick vanilla/coffee pour. Add base, heart, then top; stir 1 min. Add alcohol slowly, stir, funnel into a clean dark-glass spray bottle, shake gently.
Macerate: Seal, label/date, keep cool/dark 3-4 weeks; shake daily week 1, then rest. Sniff on paper weekly - coffee/vanilla should melt into florals.
Safety: Patch-test one spray inside elbow, wait 24h; stop if red, itchy or burning. Avoid eyes, broken skin, flames, children. External use only."""

PUBLIC_NOTES = (
    "coffee",
    "vanilla",
    "jasmine",
    "orange blossom",
    "pear",
    "pink pepper",
    "patchouli",
    "cedar",
)


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry must be 1-{MAX_CHARS} characters"
    lowered = ENTRY.lower()
    for note in PUBLIC_NOTES:
        assert note in lowered, f"public note missing from recipe: {note}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
