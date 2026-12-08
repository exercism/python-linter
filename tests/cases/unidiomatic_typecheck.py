# checks: unidiomatic-typecheck, comparison-with-callable, bad-chained-comparison
"""Type checks, comparisons with functions, and chains that mix kinds of operator."""


def square(number):
    """Square a number."""
    return number * number


def fail():
    """Always fail."""
    raise ValueError("no")


class Board:
    """A board."""

    def size(self):
        """The size."""
        return 3

    def check(self, other):
        """Compare sizes."""
        if self.size == 3:  # [comparison-with-callable]
            return True
        return other.size == self.size  # [comparison-with-callable]


def classify(value, limit):
    """Classify a value."""
    if type(value) == int:  # [unidiomatic-typecheck]
        return "int"
    if type(value) is not str:  # [unidiomatic-typecheck]
        return "not str"
    if str == type(value):  # [unidiomatic-typecheck]
        return "str"
    if type(value) == type(limit):
        return "same"
    if type(value) == type([]):  # [unidiomatic-typecheck]
        return "list"
    if value == square:  # [comparison-with-callable]
        return "function"
    if value == fail:
        return "raises"
    if square == len:
        return "both functions"
    if 0 < value is None:  # [bad-chained-comparison]
        return "odd"
    if value in limit != 3:  # [bad-chained-comparison]
        return "odd"
    return value < limit <= 10
