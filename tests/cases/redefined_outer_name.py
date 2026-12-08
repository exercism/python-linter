# checks: redefined-outer-name, redefined-builtin
"""Names that hide a module-level name or a builtin."""
from functools import reduce
from string import *

scores = [3, 1, 2]
for score in scores:
    print(score)
try:
    best = max(scores)
except ValueError as error:
    best = 0
input = "hidden"  # [redefined-builtin]


def total(scores, _unused, *list):  # [redefined-outer-name, redefined-builtin]
    """Hides scores and the builtin list."""
    best = 0  # [redefined-outer-name]
    error = None
    reduce = 1  # [redefined-outer-name]
    _ = score = 2  # [redefined-outer-name]
    ascii_letters = "abc"  # [theirs: redefined-outer-name]
    return best, error, reduce, score, ascii_letters, [score for score in scores]


def sum(numbers, id=0):  # [redefined-builtin, redefined-builtin]
    """A module-level def hides sum, and the argument hides id."""
    try:
        return numbers + id
    except TypeError as problem:
        try:
            return 0
        except TypeError as problem:  # [redefined-outer-name]
            return problem


class Shape:
    """Overriding keeps a builtin argument name quiet."""

    def resize(self, format, type):  # [redefined-builtin, redefined-builtin]
        """The first definition of the argument names."""
        return format, type


class Square(Shape):
    """An override."""

    def resize(self, format, range):  # [redefined-builtin]
        """format matches the base class, range doesn't."""
        return format, range


def counter():
    """Assignments through `global` belong to the module."""
    global dir
    dir = "up"  # [redefined-builtin]
