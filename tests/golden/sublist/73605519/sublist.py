SUBLIST = 0
SUPERLIST = 1
EQUAL = 2
UNEQUAL = 3


def _is_contiguous_sublist(smaller: list, larger: list) -> bool:
    len_small = len(smaller)
    len_large = len(larger)

    if len_small == 0:
        return True
    if len_small > len_large:
        return False

    for start in range(len_large - len_small + 1):
        if larger[start : start + len_small] == smaller:
            return True

    return False


def sublist(list_one: list, list_two: list) -> int:
    if list_one == list_two:
        return EQUAL
    if _is_contiguous_sublist(list_one, list_two):
        return SUBLIST
    if _is_contiguous_sublist(list_two, list_one):
        return SUPERLIST
    return UNEQUAL