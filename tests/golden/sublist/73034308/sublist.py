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
SUBLIST = 0
SUPERLIST = 1
EQUAL = 2
UNEQUAL = 3


def sublist(list_one, list_two):
    str_one, str_two = str(list_one), str(list_two)
    if str_one == str_two:
        return EQUAL
    else:
        if isSublist(list_one, list_two):
            return SUBLIST
        if isSublist(list_two, list_one):
            return SUPERLIST
    return UNEQUAL

def isSublist(list_one, list_two):
    if not list_one:
        return True
    one, two = len(list_one), len(list_two)
    return any(list_two[i : i + one] == list_one for i in range(two - one +1))
