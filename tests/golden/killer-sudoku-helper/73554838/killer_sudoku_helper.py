
from itertools import combinations as get_combinations


def combinations(cage_sum, cage_size, exclude=[]):
    result = []

    for combo in get_combinations(range(1, 10), cage_size):
        if sum(combo) == cage_sum and not any(
            digit in exclude for digit in combo
        ):
            result.append(list(combo))

    return result
