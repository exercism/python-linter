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


def ordinal(number):
    """Astroid takes str() of an unknown value as '', so the list is empty."""
    digits = list(str(number))
    tens, units = digits  # [unbalanced-tuple-unpacking]
    return tens, units


def start():
    """The first value astroid infers for a slice bound is the first return."""
    if random.random() > 0.5:
        return None, None
    return 4, None


class Game:
    """Slicing an empty list with bounds astroid can infer gives an empty list."""

    def __init__(self):
        self.rolls = []

    def tenth(self, pins):
        """The bounds come from plain assignments and a method's first return."""
        index = 0
        for roll in self.rolls:
            index += roll
        first, second = self.rolls[index:index + 2]  # [unbalanced-tuple-unpacking]
        frame_end, _ = start()
        rest = self.rolls[frame_end:]
        third, fourth = rest  # [unbalanced-tuple-unpacking]
        fifth, sixth = self.rolls[pins:]
        return first, second, third, fourth, fifth, sixth

    def score(self):
        """A guard that rules out the empty list leaves astroid with nothing."""
        if not self.rolls:
            raise ValueError("No rolls")
        first, second = self.rolls[0:2]
        return first + second


def evaluate(tokens):
    """A parameter's default lets astroid slice an empty list."""
    stack = []

    def pop(count=1):
        popped = stack[-count:]
        del stack[-count:]
        return popped

    for token in tokens:
        stack.append(token)
    left, right = pop(2)  # [unbalanced-tuple-unpacking]
    return left, right
