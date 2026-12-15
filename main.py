"""Kitchen Perfumery: original inspired-by DIY perfume recipe.

Writes entry.txt to $OUTPUT_DIR (default /output)."""
import os

# (ingredient, grams) grouped by fragrance layer; carrier listed last.
TOP = [("blackcurrant", 0.80), ("pear", 0.70)]
HEART = [("iris", 1.20), ("jasmine", 1.10), ("orange blossom", 0.90)]
BASE = [("praline", 1.30), ("vanilla", 1.80),
        ("patchouli", 1.00), ("tonka", 1.20)]
CARRIER = [("perfumer's alcohol", 40.00)]
CONCENTRATE_TOTAL, TOTAL = 10.00, 50.00


def layer_line(label, items):
    """Render one layer as 'Label: name 0.00g, name 0.00g.'"""
    parts = [f"{name} {grams:.2f}g" for name, grams in items]
    return f"{label}: " + ", ".join(parts) + "."


def build_entry():
    concentrate_sum = round(sum(g for _, g in TOP + HEART + BASE), 2)
    total_sum = round(concentrate_sum + sum(g for _, g in CARRIER), 2)
    assert concentrate_sum == CONCENTRATE_TOTAL, concentrate_sum
    assert total_sum == TOTAL, total_sum
    lines = ["Kitchen Perfumery: Inspired by La Vie Est Belle",
        "(original inspired-by, public notes only, not proprietary)",
        f"Makes {TOTAL:.2f}g spray: {CONCENTRATE_TOTAL:.2f}g concentrate "
        f"+ 40.00g carrier.",
        layer_line("Top", TOP), layer_line("Heart", HEART),
        layer_line("Base", BASE),
        layer_line("Carrier", CARRIER) + f" Total: {TOTAL:.2f}g.",
        "Use fragrance oils/accords labelled skin-safe for this use. "
        "On a 0.01g scale, tare a clean glass bottle; weigh base, then "
        "heart, then top; swirl 1 minute. Add alcohol, cap, shake 30 "
        "seconds. Macerate sealed, dark and cool, 2-3 weeks, shaking "
        "gently daily in week 1. Rest 2 days, decant to a spray bottle. "
        "Patch-test on inner elbow, wait 24 hours; stop if irritated.",
    ]
    return "\n".join(lines) + "\n"


def main():
    text = build_entry()
    assert 1 <= len(text) <= 800, len(text)
    assert "Patch-test" in text, "recipe must close with a patch-test note"
    assert text.count("g") >= 10, "every ingredient needs a gram amount"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")  # UTF-8, 1-800 chars
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
