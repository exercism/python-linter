# checks: not-callable
"""Calling values that aren't functions."""
LIMIT = 10
GREETING = None


class Counter:
    """A counter with a property and a method named like an attribute."""

    def __init__(self):
        self._count = 0

    @property
    def count(self):
        """The count so far."""
        return self._count

    @property
    def label(self):
        """A fixed label."""
        return "counter"

    def __dict__(self):
        return {"count": self._count}

    def show(self):
        """Mix calls that work with calls that fail."""
        total = self.count() + LIMIT()  # [not-callable, not-callable]
        state = self.__dict__()  # [theirs: not-callable]
        return self.label(), state, total  # [not-callable]

    def _checked(func):
        def wrapper(self, other):
            return func(self, other)  # [theirs: not-callable]
        return wrapper


def describe(values):
    """Call names bound to plain values, and names that may be functions."""
    numbers = [1, 2, 3]
    total = numbers()  # [not-callable]
    if GREETING is not None:
        GREETING()
    for value in values:
        value()
    callback = len
    return total, callback(values), Counter()()  # [not-callable]
