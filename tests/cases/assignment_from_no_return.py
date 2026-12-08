# checks: assignment-from-no-return
"""Assigning the result of a call that returns nothing."""


def log(message):
    """Print a message."""
    print(message)


def check(value):
    """Fail on bad values."""
    if value < 0:
        raise ValueError("negative")


def fail():
    """Always fail."""
    raise NotImplementedError


def numbers():
    """Count to three."""
    yield from range(3)


class Basket:
    """A basket of items."""

    def __init__(self):
        self.items = []

    def add(self, item):
        """Add an item."""
        self.items.append(item)

    def fill(self, items):
        """Add several items and keep the results."""
        first = self.add(items[0])  # [assignment-from-no-return]
        rest = [self.add(item) for item in items[1:]]
        return first, rest


def main(values):
    """Assign the results of several calls."""
    result = log("start")  # [assignment-from-no-return]
    checked = check(values[0])  # [assignment-from-no-return]
    failed = fail()
    counted = numbers()
    ordered = values.sort()
    copied = list(values)
    reversed_values = copied.reverse()  # [assignment-from-no-return]
    letters = ["b", "a"]
    sorted_letters = letters.sort()  # [assignment-from-no-return]
    return result, checked, failed, counted, ordered, reversed_values, sorted_letters
