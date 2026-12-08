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
    """Determine the sublist relationship between two lists."""
    if list_one == list_two:
        return EQUAL

    if _is_contiguous_sublist(list_one, list_two):
        return SUBLIST

    if _is_contiguous_sublist(list_two, list_one):
        return SUPERLIST

    return UNEQUAL



def _is_contiguous_sublist(smaller, larger):
    """Return True if smaller appears as a contiguous slice inside larger."""
    if not smaller:
        return True

    sub_len = len(smaller)
    return any(
        larger[start_idx : start_idx + sub_len] == smaller
        for start_idx in range(len(larger) - sub_len + 1)
    )
    return False