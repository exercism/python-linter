# checks: use-set-for-membership
"""Membership tests against literal lists and tuples."""

VOWELS = "aeiou"


def classify(letter, other):
    """Classify a letter."""
    if letter in ["a", "e", "i", "o", "u"]:  # [use-set-for-membership]
        return "vowel"
    if letter in ("y",):  # [use-set-for-membership]
        return "sometimes"
    if letter not in ("b", "c"):
        return "other"
    if letter in {"d", "f"}:
        return "set"
    if letter in (other, "g"):
        return "mixed"
    if 0 < len(letter) in (1, 2):  # [use-set-for-membership]
        return "short"
    return letter in VOWELS or letter in [-1, 2]
