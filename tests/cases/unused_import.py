# checks: unused-import, unused-wildcard-import
"""Imports that the file never uses."""
import os  # [unused-import]
import sys
import collections.abc  # [unused-import]
import json as _json  # [unused-import]
import csv as unused_csv
from math import pi, tau  # [unused-import]
from string import *  # [theirs: unused-wildcard-import]
from typing import TYPE_CHECKING, List

if TYPE_CHECKING:
    from decimal import Decimal

__all__ = ["exported"]
from itertools import chain as exported


def area(radius: "List[float]") -> float:
    return pi * radius[0] ** 2 + len(ascii_letters)


def lazy():
    import re  # [unused-import]
    import random
    return random.random()


print(area([1.0]), lazy(), sys.argv)
