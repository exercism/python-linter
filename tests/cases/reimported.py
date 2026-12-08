# checks: reimported, import-self
"""Reimports in a small inventory module."""
import math
import collections
from os import path, path  # [reimported]
from itertools import chain
import math  # [reimported]
import reimported  # [import-self]
from reimported import total_value, count_items  # [import-self, import-self]
import reimported.helpers

try:
    import json
except ImportError:
    import json as json_module


def total_value(prices):
    """Sum the prices."""
    import math  # [reimported]
    from itertools import chain  # [reimported]
    return math.fsum(chain(prices))


def count_items(items):
    """Count each item."""
    from collections import Counter
    import collections  # [reimported]
    return Counter(items), collections, json, json_module, path, reimported


def describe(item):
    """Describe one item."""
    if item:
        import string
    else:
        import string
    return string.capwords(item)
