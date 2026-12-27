"""Can we brew this batch? A simplified example of one rule: unknown is never zero, and never "enough".

Weights are compared as exact fractions, so rounding can't turn a shortage into "enough".
"""
from dataclasses import dataclass
from fractions import Fraction

GRAMS = {"g": Fraction(1), "kg": Fraction(1000), "lb": Fraction("453.59237"), "oz": Fraction("28.349523125")}


@dataclass(frozen=True)
class Amount:
    value: str | None      # text such as "0.1", so it stays exact; None when nobody recorded it
    unit: str | None


def in_grams(amount):
    """The weight in grams, or None when it can't be known."""
    if amount is None or amount.value is None or amount.unit not in GRAMS:
        return None
    return Fraction(amount.value) * GRAMS[amount.unit]


def check_ingredient(needed, on_hand):
    """Return "enough", "short" or "unknown"."""
    need, have = in_grams(needed), in_grams(on_hand)
    if need is None or have is None or need <= 0:
        return "unknown"
    return "enough" if have >= need else "short"


def check_batch(recipe, stock):
    """Check every ingredient. recipe and stock map an ingredient name to an Amount.

    One certain shortage means "no". "yes" needs every ingredient to be confirmed.
    """
    results = {name: check_ingredient(needed, stock.get(name)) for name, needed in recipe.items()}
    if "short" in results.values():
        verdict = "no"
    elif results and all(r == "enough" for r in results.values()):
        verdict = "yes"
    else:
        verdict = "can't confirm"
    return verdict, results
