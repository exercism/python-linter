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


def sublist(list_one, list_two):
    def is_sublist(list_one, list_two):
        # return True if a is a continuous sublist of b
        len_one = len(list_one)
        len_two = len(list_two)
        if len_one == 0:
            #list_one和list_two都是空的情况会在外层处理，这一层默认两个list都非空，当list_one时必然是list_two的sublist
            return True
        if len_one > len_two:
            return False
        #循环处理len_one < len_two的情况
        for item in range(len_two - len_one + 1):
            if list_one == list_two[item:item + len_one]:
                return True
        return False

    if list_one == list_two:
        return EQUAL
    elif is_sublist(list_one, list_two):
        return SUBLIST
    elif is_sublist(list_two, list_one):
        return SUPERLIST
    else:
        return UNEQUAL
