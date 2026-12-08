# checks: unnecessary-negation
"""Negations that a different operator could replace."""

LIMIT = 10
NAMES = ["ann", "bob"]


def check(value):
    """Check a value."""
    if not not value:  # [unnecessary-negation]
        return True
    if not LIMIT > 5:  # [unnecessary-negation]
        return False
    if not "ann" in NAMES:  # [unnecessary-negation]
        return False
    if not value > 5:
        return False
    if not {1} <= {1, 2}:
        return False
    if not LIMIT == None:
        return False
    return not len(NAMES) == 2  # [unnecessary-negation]


class Pair:
    """Two values."""

    def __init__(self, left):
        self.left = left

    def __eq__(self, other):
        return self.left == other.left

    def __ne__(self, other):
        return not self == other
