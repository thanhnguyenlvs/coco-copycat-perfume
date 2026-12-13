import os

RECIPE = """Mademoiselle-ish, mixed in an afternoon (10 ml spray)
You need: a 10 ml glass spray bottle, a pipette, 8 ml perfumer's alcohol (or 190-proof vodka), essential/fragrance oils.
1. Base first, into the bottle: 6 drops patchouli, 3 vetiver, 5 vanilla, 6 white musk. Swirl 10 seconds.
2. Heart: 6 drops rose, 5 jasmine, 4 lychee fragrance oil. Swirl again.
3. Top last, so it stays bright: 8 drops sweet (Sicilian) orange, 7 bergamot.
4. Fill with alcohol, cap, shake 30 seconds. Rest 48 hours in a dark drawer, shake daily; wear from day 3.
Twist: lychee before citrus, so the sparkle lands on fruit, not flowers — juicy first, clean patchouli after. Too sharp? Add 2 drops vanilla; too sweet, 2 more bergamot.
Patch-test first; citrus oils + sun don't mix, so spray where clothes cover."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(RECIPE + "\n")
