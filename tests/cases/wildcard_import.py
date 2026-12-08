# checks: wildcard-import, multiple-imports, import-outside-toplevel
"""Wildcards, combined imports and imports inside functions."""
from math import *  # [wildcard-import]
from string import ascii_letters, digits
import os, sys  # [multiple-imports]
import re as regex

if sys.version_info >= (3, 11):
    import tomllib


def parse(text):
    """Split the text into words."""
    import json  # [import-outside-toplevel]
    from collections import Counter, deque  # [import-outside-toplevel]
    return json.loads(text), Counter(text), deque(text)


class Board:
    """A game board."""
    import random  # [import-outside-toplevel]

    def shuffle(self, cells):
        """Shuffle the cells."""
        if cells:
            from random import shuffle  # [import-outside-toplevel]
            shuffle(cells)
        return cells


def letters():
    """Every letter and digit."""
    return [regex, os, tomllib, ascii_letters, digits, pi]
