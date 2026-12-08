
SUBLIST = 0
SUPERLIST = 1
EQUAL = 2
UNEQUAL = 3


def sublist(list_one, list_two):

    if list_one == list_two:
        return EQUAL

    def is_sublist(small, big):
        for i in range(len(big) - len(small) + 1):
            if big[i:i + len(small)] == small:
                return True
        return False

    if is_sublist(list_one, list_two):
        return SUBLIST

    if is_sublist(list_two, list_one):
        return SUPERLIST

    return UNEQUAL
