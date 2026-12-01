"""Pitch the 1 kg High-Protein Pizza -- make.fun entry.

Writes the pitch to /output/entry.txt. Python standard library only;
deterministic: the same bytes on every run.
"""

import os

ENTRY = (
    "One kilo of pizza, 130 grams of protein, zero compromise. "
    "The base is 250g Greek yoghurt kneaded with 250g self-raising flour "
    "\u2014 no yeast, no waiting, just a soft dough that crisps in a home oven. "
    "Spread 150g tomato passata, scatter 150g torn mozzarella, then 150g "
    "sliced grilled chicken breast and a handful of spinach. "
    "Twenty minutes at 220\u00b0C and it comes out blistered, cheesy, properly "
    "pizza \u2014 the crust crackles, the cheese pulls, the chicken stays juicy. "
    "Shop-bought everything, one bowl, one tray. Bake it tonight: a whole "
    "kilo, and every slice earns its place."
)


def validate_entry(text):
    """Check the pitch against the bounty gate before writing it."""
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if not 1 <= len(text) <= 600:
        raise ValueError("entry must be 1 to 600 characters, got %d" % len(text))
    if "\n" in text:
        raise ValueError("entry must be a single line")
    return text


def main():
    validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
