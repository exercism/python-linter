# checks: unbalanced-tuple-unpacking
"""Unpacking a sequence into the wrong number of names."""
import random

COLORS = ("red", "green", "blue")


def pair():
    """One return of a tuple."""
    return 1, 2


def either():
    """Two returns give two values, so Pylint can't be sure."""
    if random.random() > 0.5:
        return 1, 2
    return 1, 2, 3


def collect(words):
    """Pylint infers the empty list and ignores the appends."""
    found = []
    for word in words:
        found.append(word)
    return found


def unpack(other):
    """Each of these unpacks a value Pylint can work out."""
    red, green = COLORS  # [unbalanced-tuple-unpacking]
    first, second, third = pair()  # [unbalanced-tuple-unpacking]
    left, right = either()
    one, two = collect(["a", "b"])  # [unbalanced-tuple-unpacking]
    alpha, beta = tuple("abc")  # [unbalanced-tuple-unpacking]
    head, *tail = COLORS
    low, high = other
    total = 1, 2
    total += (3,)
    small, big = total  # [theirs: unbalanced-tuple-unpacking]
    return red, green, first, second, third, left, right, one, two, alpha, beta, head, tail, low, high, small, big


class Robot:
    """`self.name` with one assignment in the class."""

    def __init__(self):
        self.position = (0, 0, 0)

    def move(self):
        """Unpacks the position."""
        x_pos, y_pos = self.position  # [unbalanced-tuple-unpacking]
        return x_pos, y_pos


class BaseRobot:
    """Pylint skips classes that look abstract."""

    def move(self):
        """Not reported."""
        x_pos, y_pos = 1, 2, 3
        return x_pos, y_pos
