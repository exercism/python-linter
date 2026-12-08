
from functools import lru_cache
from itertools import combinations


def total(basket):

    discounts = {
        1: 0,
        2: 5,
        3: 10,
        4: 20,
        5: 25
    }

    counts = tuple(basket.count(i) for i in range(1, 6))

    @lru_cache(maxsize=None)
    def calculate(counts):

        if sum(counts) == 0:
            return 0

        best_price = float("inf")

        available = [
            i for i in range(5) if counts[i] > 0
        ]

        for size in range(1, len(available) + 1):

            for group in combinations(available, size):

                new_counts = list(counts)

                for book in group:
                    new_counts[book] -= 1

                group_price = (
                    size * 800 * (100 - discounts[size]) // 100
                )

                remaining_price = calculate(tuple(new_counts))

                best_price = min(
                    best_price,
                    group_price + remaining_price
                )

        return best_price

    return calculate(counts)

