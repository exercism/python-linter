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
SUBLIST = 3
SUPERLIST = 4
EQUAL = 1
UNEQUAL = 0


def is_sublist(list_one, list_two):
    """Checks if list_one is a sublist of list_two.

    The two lists must be nonempty and len(list_one) must be <= len(list_two)
    """

    len_1, len_2 = len(list_one), len(list_two)
    
    for index_2 in range(len_2 - len_1 + 1):
        if list_one == list_two[index_2: index_2 + len_1]:
            return True
    return False

    
def sublist(list_one, list_two):
    if list_one == []:
        if list_two == []:
            return EQUAL
        return SUBLIST
    if list_two == []:
        return SUPERLIST

    if len(list_one) == len(list_two):
        if is_sublist(list_one, list_two):
            return EQUAL
        return UNEQUAL

    if len(list_one) < len(list_two):
        if is_sublist(list_one, list_two):
            return SUBLIST
        return UNEQUAL
        
    if is_sublist(list_two, list_one):
        return SUPERLIST
    return UNEQUAL
        
