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
SUBLIST = 1
SUPERLIST = 2
EQUAL = 3
UNEQUAL = 4

def is_equal(l1, l2):
    if len(l1) == len(l2):
        for i in range(len(l1)):
            i1 = l1[i]
            i2 = l2[i]
            if i1 != i2:
                return False
        return True
    return False

def is_sublist(l1, l2):
    if len(l1) < len(l2):
        for i in range(len(l2)):
            if i + len(l1) <= len(l2):
                if l2[i:i + len(l1)] == l1:
                    return True
    return False

def sublist(l1, l2):
    if is_equal(l1, l2):
        return EQUAL
    if is_sublist(l1, l2):
        return SUBLIST
    if is_sublist(l2, l1):
        return SUPERLIST
    return UNEQUAL