
from itertools import combinations as iter_combinations


def combinations(target, size, exclude):

    # Digits must be between 1 and 9
    available = [
        digit for digit in range(1, 10)
        if digit not in exclude
    ]

    result = []

    # Generate combinations without repeated digits
    for combo in iter_combinations(available, size):

        if sum(combo) == target:
            result.append(list(combo))

    # Return sorted combinations
    return sorted(result)

from itertools import combinations as iter_combinations


def combinations(target, size, exclude):

    # Digits must be between 1 and 9
    available = [
        digit for digit in range(1, 10)
        if digit not in exclude
    ]

    result = []

    # Generate combinations without repeated digits
    for combo in iter_combinations(available, size):

        if sum(combo) == target:
            result.append(list(combo))

    # Return sorted combinations
    return sorted(result)
