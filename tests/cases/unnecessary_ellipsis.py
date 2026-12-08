# checks: unnecessary-ellipsis
"""Ellipsis statements."""
from typing import Protocol


def stub():
    ...


def documented():
    """It has a docstring."""
    ...  # [unnecessary-ellipsis]


def busy(value):
    ...  # [unnecessary-ellipsis]
    return value


class Shape(Protocol):
    """A protocol."""

    def area(self):
        """The area."""
        ...


class Square:
    """A square."""

    def area(self):
        """The area."""
        ...  # [unnecessary-ellipsis]


def branches(value):
    """Branch."""
    if value:
        ...
    else:
        print(value)
        ...  # Pylint counts the statements of the `if` body here.
    return [..., value]
