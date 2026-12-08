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
UNEQUAL = None


def sublist(list_one, list_two):
    """
    Determine the state of two lists : Equal, Sublist, Superlist, Unequal
    input: list[int], list[int]
    return: state
    """
    if len(list_one) == len(list_two):
        for idx, num in enumerate(list_one):
            if not num == list_two[idx]:
                return UNEQUAL
        return EQUAL

    if len(list_one) > len(list_two):
        return check_is_contain(list_one, list_two, SUPERLIST)

    if len(list_one) < len(list_two):
        return check_is_contain(list_two, list_one, SUBLIST)
        
    return 5

def check_is_contain(list_one, list_two, result_state):
    """
    Determine if list one containts list two
    input: list[int], list[int], state
    return: state
    """
    if not len(list_two):
        return result_state
    
    is_sublist = False
    
    for dif in range(len(list_one) - len(list_two) + 1):#dif=1

        for idx, num in enumerate(list_two):
            if not num == list_one[idx + dif]:
                is_sublist = False
                break
            else:
                is_sublist = True

        if is_sublist:
            return result_state

    return UNEQUAL
