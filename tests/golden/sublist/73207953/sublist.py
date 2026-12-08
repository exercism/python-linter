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
    if list_one == [] and list_two != []:
        return SUBLIST
    elif list_one != [] and list_two == []:
        return SUPERLIST
    elif list_one == list_two:
        return EQUAL
    elif list_one != list_two and len(list_one) > len(list_two):
        for i, char in enumerate(list_one):
            if char in list_two and list_two == list_one[i : i + len(list_two)]:
                return SUPERLIST
        else:
            return UNEQUAL
    elif list_one != list_two and len(list_one) < len(list_two):
        for i, char in enumerate(list_two):
            if char in list_one and list_one == list_two[i : i + len(list_one)]:
                return SUBLIST
        else: 
            return UNEQUAL
    else:
        return UNEQUAL
                
            
        
