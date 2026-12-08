from collections import Counter
from functools import lru_cache

GROUP_PRICES = {
    1: 800,
    2: 1520,
    3: 2160,
    4: 2560,
    5: 3000,
}


def total(basket):
    if not basket:
        return 0

    initial_counts = tuple(sorted(Counter(basket).values(), reverse=True))

    @lru_cache(maxsize=None)
    def min_cost(counts):
        if not counts:
            return 0

        best = float("inf")
        max_group_size = len(counts)

        for k in range(1, max_group_size + 1):
            updated = list(counts)
            for i in range(k):
                updated[i] -= 1
            next_counts = tuple(sorted((c for c in updated if c > 0), reverse=True))
            cost = GROUP_PRICES[k] + min_cost(next_counts)
            if cost < best:
                best = cost

        return best

    return min_cost(initial_counts)
    