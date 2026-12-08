# checks: duplicate-key, duplicate-value
"""Repeated keys and values in displays."""


class Color:
    """Constants."""

    RED = 1


SCORES = {  # [duplicate-key]
    "a": 1,
    "b": 2,
    "a": 3,
}
PAIRS = {"x": 1, "x": 2}  # [duplicate-key]
NAMES = {Color.RED: "red", Color.RED: "crimson"}  # [duplicate-key]
NUMBERS = {1: "one", True: "yes"}  # [duplicate-key]
LETTERS = {"a", "b", "a"}  # [duplicate-value]
MIXED = {1, 1.0, "1"}  # [duplicate-value]


def build(key):
    """Names are not compared."""
    return {key: 1, key: 2}, {key, key}
