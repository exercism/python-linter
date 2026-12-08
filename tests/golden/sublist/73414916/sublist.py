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


def sublist_one_two(list_one, list_two):
    len_one, len_two = len(list_one), len(list_two)
    if len_one == 0:
        return True
    if len_two == 0:
        return False
    return any(list_one == list_two[idx:idx+len_one] for idx in range(len_two-len_one+1))

def sublist(list_one, list_two):
    if list_one == list_two:
        return EQUAL
    if sublist_one_two(list_one, list_two):
        return SUBLIST
    if sublist_one_two(list_two, list_one):
        return SUPERLIST
    return UNEQUAL