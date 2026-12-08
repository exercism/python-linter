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
SUBLIST = "SUBLIST"
SUPERLIST = "SUPERLIST"
EQUAL = "EQUAL"
UNEQUAL = "UNEQUAL"


def sublist(list_one, list_two):
    """Determine relation between lists"""
    if len(list_one) == len(list_two) and all(list_one[iterator] == list_two[iterator] for iterator, element in enumerate(list_one)):
        return EQUAL
    if len(list_one) < len(list_two):
        for iterator, element in enumerate(list_two):
            if iterator <= len(list_two) - len(list_one) and sublist(list_one, list_two[iterator: iterator + len(list_one)]) == EQUAL:
                return SUBLIST
    if len(list_two) < len(list_one) and sublist(list_two, list_one) == SUBLIST:
        return SUPERLIST
    return UNEQUAL
            
    
    
