"""Write a beginner DIY perfume recipe inspired by Black Opium's public notes.

The bounty asks for one text of at most 1000 characters: grams per
ingredient for a small batch, simple mixing steps, maceration and curing
time, and patch-test safety notes. The program validates the character
limit and that every public note is named before writing ``entry.txt``.
"""

import os
from pathlib import Path

MAX_CHARS = 1000

ENTRY = """Midnight Kitchen - inspired by Black Opium's public notes, not a copy. Makes 50g (about 60ml) at 20% strength. Weigh on a 0.1g scale:
Base: vanilla absolute 2.5g, patchouli oil 1.0g, cedarwood oil 1.0g.
Heart: coffee absolute (or CO2 extract) 1.5g, jasmine absolute 1.5g, orange blossom absolute 1.0g.
Top: pear accord/fragrance oil 1.0g, pink pepper oil 0.5g.
Carrier: perfumer's alcohol (95% ethanol) 40.0g.
Method: Warm the beaker in warm (not hot) water so thick vanilla and coffee pour. Add base, then heart, then top; stir 1 minute. Pour in alcohol slowly, stir again, funnel into a clean dark-glass spray bottle and shake gently.
Macerate: Seal, label with the date, keep cool and dark 3-4 weeks; shake once daily for week 1, then leave undisturbed. Smell on paper weekly; coffee and vanilla should soften into the florals.
Safety: Patch-test one spray inside the elbow; wait 24 hours and stop if red, itchy or burning. Avoid eyes, broken skin, flames and children. External use only."""

NOTES = (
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
    for note in NOTES:
        assert note in lowered, f"public note missing from recipe: {note}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
