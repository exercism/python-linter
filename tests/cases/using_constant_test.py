# checks: using-constant-test, missing-parentheses-for-call-in-test
"""Conditions that are always true."""
import math


def is_ready():
    """A function."""
    return True


def numbers():
    """A generator."""
    yield 1


class Robot:
    """A class with methods."""

    def move(self):
        """A method used without calling it."""
        if self.move:  # [using-constant-test]
            pass
        if self.helper:  # [missing-parentheses-for-call-in-test, using-constant-test]
            pass
        if self.name:
            pass

    @staticmethod
    def helper():
        """A static method."""
        return 1

    @property
    def name(self):
        """A property may be falsy."""
        return ""


if is_ready:  # [missing-parentheses-for-call-in-test, using-constant-test]
    pass
if is_ready():
    pass
if math:  # [using-constant-test]
    pass
if Robot:  # [using-constant-test]
    pass
if len:  # [using-constant-test]
    pass
if (1, 2):  # [using-constant-test]
    pass
STREAM = numbers()
if STREAM:  # [using-constant-test]
    pass
COUNT = 0
if COUNT:
    pass
VALUES = [n for n in range(3) if is_ready]  # [missing-parentheses-for-call-in-test, using-constant-test]
LABEL = "on" if Robot().move else "off"  # [using-constant-test]
