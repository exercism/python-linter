"""
This exercise stub and the test suite contain several enumerated constants.

Enumerated constants can be done with a NAME assigned to an arbitrary,
but unique value. An integer is traditionally used because it’s memory
efficient.
It is a common practice to export both constants and functions that work with
those constants (ex. the constants in the os, subprocess and re modules).

You can learn more here: https://en.wikipedia.org/wiki/Enumerated_type
"""

# Possible sublist categories.
# Change the values as you see fit.
"""
This exercise stub and the test suite contain several enumerated constants.
Enumerated constants can be done with a NAME assigned to an arbitrary,
but unique value. An integer is traditionally used because it's memory
efficient. It is a common practice to export both constants and functions that
work with those constants (ex. the constants in the os, subprocess and re
modules).

You can learn more here: https://en.wikipedia.org/wiki/Enumerated_type
"""

# Possible sublist categories.
# Change the values as you see fit.
SUBLIST = 0
SUPERLIST = 1
EQUAL = 2
UNEQUAL = 3


def sublist(list_one, list_two):
    if list_one == list_two:
        return EQUAL

    if _is_contiguous_sublist(list_one, list_two):
        return SUBLIST

    if _is_contiguous_sublist(list_two, list_one):
        return SUPERLIST

    return UNEQUAL


def _is_contiguous_sublist(smaller, larger):
    len_small = len(smaller)
    len_large = len(larger)

    if len_small == 0:
        return True

    if len_small > len_large:
        return False

    for start in range(len_large - len_small + 1):
        if larger[start : start + len_small] == smaller:
            return True

    return False