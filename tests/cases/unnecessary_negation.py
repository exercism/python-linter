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


def greet(name=""):
    """A default counts as the parameter's one value, because astroid can't infer the rest."""
    return "you" if not name == "" else name  # [unnecessary-negation]


def convert(card):
    """int() of an unknown value gives an int, and str() gives a str."""
    if not int(card) >= 2:  # [unnecessary-negation]
        return False
    return not str(card)[-2:] == "11"  # [unnecessary-negation]


def collect(rows):
    """An augmented assignment that astroid can't infer leaves the first value as the only one."""
    found = ""
    for row in rows:
        found += row
    count = 0
    for _ in rows:
        count += 1
    if not count == 3:
        return False
    return not "x" in found  # [unnecessary-negation]


class Alien:
    """Astroid can't infer `self.health -= 1`, so `self.health` has one value."""

    def __init__(self, name):
        self.health = 3
        self.name = name

    def hit(self):
        """Lose a point."""
        if not self.health <= 0:  # [unnecessary-negation]
            self.health -= 1
        return not self.name == ""
