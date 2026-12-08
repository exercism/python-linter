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
UNEQUAL = 2



def sublist(list_one, list_two):
    """Sublist function"""

    list_not_eq = False
    
    if len(list_one) == len(list_two):
        for index, item in enumerate(list_one):
            if list_one[index] != list_two[index]:
                list_not_eq = True
                break
    
    if len(list_one) > 0 and len(list_two) == 0:
        return SUPERLIST
    if len(list_one) == 0 and len(list_two) > 0:
         return SUBLIST

    if len(list_one) > len(list_two):
        small_list = len(list_two)
        for index in range(len(list_one) - small_list +1):
            if list_one[index: index + small_list] == list_two:
                return SUPERLIST
        return UNEQUAL

    if len(list_one) < len(list_two):
        small_list = len(list_one)
        for index in range(len(list_two) - small_list +1):
            if list_two[index: index + small_list] == list_one:
                return SUBLIST
        return UNEQUAL
        
    if list_not_eq:
        return UNEQUAL
    else:
        return EQUAL