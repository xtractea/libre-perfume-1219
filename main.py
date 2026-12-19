"""Kitchen perfumery: an original inspired-by-Libre recipe (one small bottle).

Built from the publicly known note family only -- lavender and citrus on
top, orange blossom and jasmine in the heart, musk/vanilla/cedar below --
with my own gram amounts, tuned for a beginner's first 30 g batch.
"""
import os
from pathlib import Path

SECTIONS = [
    ("Libre-Inspired Kitchen Perfume (30 g bottle)",
     "My original take on the public notes; not the brand formula."),
    ("Ingredients (grams)",
     "Perfumer's alcohol 24.0; lavender oil 1.8; mandarin oil 0.9; "
     "blackcurrant bud absolute 0.3; petitgrain oil 0.6; orange blossom "
     "absolute 0.7; jasmine absolute 0.5; synthetic musk 0.6; vanilla "
     "absolute 0.4; cedarwood oil 0.2. Total 30.0 g."),
    ("Steps",
     "1) Weigh the alcohol into a clean glass bottle. 2) Add base notes "
     "(musk, vanilla, cedar), swirl gently. 3) Add heart notes (orange "
     "blossom, jasmine, half the lavender), swirl. 4) Add top notes "
     "(rest of lavender, mandarin, blackcurrant, petitgrain). 5) Cap, "
     "shake 30 seconds, macerate in a dark cupboard 14 days, shaking "
     "daily, then cure 7 more days. 6) Chill overnight, coffee-filter "
     "into a spray bottle; lavender should read first, vanilla last."),
    ("Safety",
     "Patch-test one spray on the inner elbow and wait 24 hours before "
     "wearing; keep away from eyes, broken skin, children and flames."),
]


def recipe():
    text = "\n".join(f"{title}: {body}" for title, body in SECTIONS)
    assert len(text) <= 1000, len(text)
    return text


def main():
    text = recipe()
    if Path("/output").is_dir():
        dest = Path("/output/entry.txt")
    elif os.environ.get("MAKEFUN_OUTPUT_DIR"):
        dest = Path(os.environ["MAKEFUN_OUTPUT_DIR"]) / "entry.txt"
    else:
        dest = Path("entry.txt")
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
