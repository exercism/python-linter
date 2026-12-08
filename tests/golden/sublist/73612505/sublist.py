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

"""check for sublists"""
def is_sublist(larger_list, smaller_list):
    """checks if a smaller list is a sublist"""
    smaller_list_length = len(smaller_list)
    larger_list_length = len(larger_list)
    if smaller_list_length == 0:
        return True
    for index in range(0, larger_list_length - smaller_list_length + 1):
        if larger_list[index: index + smaller_list_length] == smaller_list:
            return True
    return False

def sublist(list_one, list_two):
    """checks relation between two lists"""
    if len(list_one) == len(list_two):
        return EQUAL if list_one == list_two else UNEQUAL
    if len(list_one) < len(list_two) and is_sublist(list_two, list_one):
        return SUBLIST
    if len(list_one) > len(list_two) and is_sublist(list_one, list_two):
        return SUPERLIST
    return UNEQUAL
        
    
        
        
