from collections import Counter
from functools import lru_cache
from itertools import combinations


def total(basket):
    if not basket:
        return 0

    prices = {
        1: 800,
        2: 1520,
        3: 2160,
        4: 2560,
        5: 3000
    }

    counts = Counter(basket)
    initial_state = tuple(sorted(counts.values(), reverse=True))

    @lru_cache(maxsize=None)
    def find_minimum(state):
        if not state or all(count == 0 for count in state):
            return 0

        minimum = float("inf")

        available = [
            i for i, count in enumerate(state)
            if count > 0
        ]

        for group_size in range(1, len(available) + 1):
            for group in combinations(available, group_size):

                new_state = list(state)

                for index in group:
                    new_state[index] -= 1

                new_state = tuple(
                    sorted(
                        (count for count in new_state if count > 0),
                        reverse=True
                    )
                )

                cost = prices[group_size] + find_minimum(new_state)

                minimum = min(minimum, cost)

        return minimum

    return find_minimum(initial_state)