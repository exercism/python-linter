# checks: dangerous-default-value
"""Mutable default values."""
from collections import defaultdict

EMPTY = []
NAMES = ("a", "b")


class Registry(dict):
    """A dict subclass."""


def literals(items=[], counts={}, seen={1}):  # [dangerous-default-value, dangerous-default-value, dangerous-default-value]
    """Literal lists, dicts and sets."""
    return items, counts, seen


def calls(items=list(), groups=defaultdict(list), registry=Registry()):  # [dangerous-default-value, dangerous-default-value, dangerous-default-value]
    """Calls that build mutable values."""
    return items, groups, registry


def named(items=EMPTY, *, extra=[]):  # [dangerous-default-value, dangerous-default-value]
    """A module constant that holds a list, and a keyword-only default."""
    return items, extra


def safe(items=None, names=NAMES, frozen=frozenset(), squares=[n * n for n in range(3)]):
    """Immutable values and comprehensions are allowed."""
    return items, names, frozen, squares


def recite():
    """A default reads the enclosing scope, even when the parameter has the same name."""
    nouns = ["house", "malt"]

    def verse(number, nouns=nouns):  # [dangerous-default-value]
        return nouns[number]
    return verse(0)


class Garden:
    """A default can read a name from the class body."""

    students = ["Alice", "Bob"]

    def __init__(self, diagram, names=students):  # [dangerous-default-value]
        self.diagram = diagram
        self.names = names
