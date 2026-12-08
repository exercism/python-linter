# checks: function-redefined
"""Names defined twice."""
import json


def parse(text):
    """The first definition."""
    return text


def parse(text):  # [function-redefined]
    """The second definition."""
    return text.strip()


def json():  # [function-redefined]
    """Shadows the import."""


try:
    from math import isqrt
except ImportError:
    def isqrt(number):
        """A fallback in the except clause."""
        return int(number ** 0.5)

if json:
    def helper():
        """One branch."""
else:
    def helper():
        """The other branch."""


class Shape:
    """A class with a property."""

    @property
    def size(self):
        """The getter."""
        return 1

    @size.setter
    def size(self, value):
        """The setter."""
        print(value)

    def area(self):
        """The first method."""
        return 0

    def area(self):  # [function-redefined]
        """The second method."""
        return 1


class Shape:  # [function-redefined]
    """A second class."""


def _(value):
    """Dummy names may be reused."""
    return value


def _(value):
    """Dummy names may be reused."""
    return value
