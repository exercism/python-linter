# checks: wrong-import-position, ungrouped-imports
"""Imports after code, and imports from one package split apart."""
from __future__ import annotations

import os.path
import sys
import os  # [ungrouped-imports]
from collections import Counter
from typing import TYPE_CHECKING
from collections import deque  # [ungrouped-imports]
import numpy, json

__version__ = "1.0"

try:
    import tomllib
except ImportError:
    tomllib = None

if TYPE_CHECKING:
    from os import PathLike

if sys.platform == "win32":
    import os as nt_os

LIMIT = 10
import re  # [wrong-import-position]
import string, math  # [wrong-import-position, wrong-import-position]


def score(word):
    """Score a word."""
    return sum(string.ascii_lowercase.index(letter) for letter in word)


from functools import reduce  # [wrong-import-position]
"A note between functions."
from itertools import chain  # pylint: disable=wrong-import-position
WIDTH = 4  # pylint: disable=wrong-import-position
import random


def roll():
    """Roll the dice."""
    return random.choice(range(WIDTH)), reduce, chain, re, math, Counter, deque, numpy, json, os, nt_os, PathLike
