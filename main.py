"""Write my inspired-by perfume recipe into entry.txt."""

import os
from pathlib import Path

ENTRY = """Inspired-by, not the original formula: a sweet floral 20 g batch.
Top: blackcurrant oil 0.3 g, pear oil 0.5 g.
Heart: iris oil 0.6 g, jasmine oil 0.5 g, orange blossom oil 0.4 g.
Base: praline accord 0.7 g, vanilla oil 0.6 g, patchouli oil 0.2 g, tonka oil 0.4 g.
Carrier: perfumer's alcohol 15.8 g (20 g total).
In a clean glass bottle on a 0.1 g scale, weigh in the base, then heart, then top; add the alcohol, cap, and swirl gently until clear.
Macerate 14 days in a dark cupboard, swirling daily; chill 1 hour, then coffee-filter only if cloudy.
Patch test first: dab a drop inside your elbow, wait 24 hours, and do not wear it if skin reddens or itches."""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {target.name} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
