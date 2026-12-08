
from itertools import combinations


def combinations(cage_sum, cage_size, exclude=None):
    if exclude is None:
        exclude = []

    excluded = set(exclude)

    return [
        list(combo)
        for combo in __import__("itertools").combinations(
            (digit for digit in range(1, 10) if digit not in excluded),
            cage_size
        )
        if sum(combo) == cage_sum
    ]


def all_combinations(cage_sum, cage_size):
    return combinations(cage_sum, cage_size)


def sum_possible(cage_sum, cage_size, exclude=None):
    return bool(combinations(cage_sum, cage_size, exclude))
