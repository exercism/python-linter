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
SUBLIST = 'sub'
SUPERLIST = 'super'
EQUAL = 'equal'
UNEQUAL = 'unequal'

def is_equal(list_a, list_b):
    """Returns true if the given lists have matching members.
    Parameters:
        list_a (list[str]): A list of items to compare.
        list_b (list[str]): A list of items to compare.
    Returns:
        bool: True if the lists are identical.
    """
    if len(list_a) != len(list_b): return False

    return not any(item != list_b[index] for (index, item) in enumerate(list_a))
        
#    for index, item in enumerate(list_a):
#        if item != list_b[index]: return False
#    return True

def is_sublist(shorter: list, longer: list):
    """Returns true if the shorter list is a sublist of the longer.
    Parameters:
        shorter (list[str]): A list of items to compare.
        longer (list[str]): A list of items to compare.
    Returns:
        bool: True if the shorter list is in the longer list.
    """
    size = len(shorter)
    count = len(longer)
    start = 0
    while start + size < count:
        try: pos = longer.index(shorter[0], start)
        except ValueError: return False
        if is_equal(shorter, longer[pos:size+pos]): return True
        start += 1
    return False

def sublist(list_one, list_two):
    """Tests whether the first list is a sub-list, super-list, equal, or
    unequal to the second list.
    Parameters:
        list_one (list[str]): A list of items to compare.
        list_two (list[str]): A list of items to compare.
    Returns:
        str: The classification of the first list.
    """
    size_one = len(list_one)
    size_two = len(list_two)

    if size_one == 0 and size_two > 0: return SUBLIST
    if size_two == 0 and size_one > 0: return SUPERLIST

    if size_one < size_two:
        return SUBLIST if is_sublist(list_one, list_two) else UNEQUAL

    if size_two < size_one:
        return SUPERLIST if is_sublist(list_two, list_one) else UNEQUAL

    return EQUAL if is_equal(list_one, list_two) else UNEQUAL
