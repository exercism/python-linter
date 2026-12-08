# checks: missing-function-docstring, missing-class-docstring, missing-module-docstring, empty-docstring
"""Docstrings on functions, classes and methods. Short ones need none."""
import functools


def double(value):
    return value * 2


def total_above(values, limit):  # [missing-function-docstring]
    total = 0
    for value in values:
        total += value
    if total > limit:
        return total
    return 0


@functools.lru_cache
def cached(number):  # [missing-function-docstring]
    first = number
    second = first
    third = second
    return third


def blank():  # [empty-docstring]
    """ """


def _private_helper(values):
    first = values[0]
    last = values[-1]
    middle = values[1:-1]
    rest = (first, last)
    return middle, rest


class Garden:  # [missing-class-docstring]
    def __init__(self, plants):
        self.plants = plants

    def count(self):
        return len(self.plants)

    def plant_names(self):  # [missing-function-docstring]
        names = []
        for plant in self.plants:
            names.append(plant)
        names.sort()
        return names

    def outer(self):
        """Nested functions need no docstring."""
        def inner():
            first = 1
            second = first
            third = second
            fourth = third
            return fourth
        return inner


class Shout(str):
    """A loud string."""

    def upper(self):
        text = str(self)
        text = text.strip()
        text = text + "!"
        text = text.upper()
        return text
