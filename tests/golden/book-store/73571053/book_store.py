from itertools import combinations
from functools import lru_cache

prices = [0, 800, 1520, 2160, 2560, 3000]

def total(basket):
    counts = [0, 0, 0, 0, 0]

    for book in basket:
        counts[book - 1] += 1

    @lru_cache(maxsize=None)
    def best_price(counts):
        if not any(counts):
            return 0

        books = [i + 1 for i, count in enumerate(counts) if count > 0]
        best = float("inf")

        for size in range(1, len(books) + 1):
            for group in combinations(books, size):
                new_counts = list(counts)

                for book in group:
                    new_counts[book - 1] -= 1

                price = prices[len(group)] + best_price(tuple(new_counts))

                if price < best:
                    best = price

        return best

    return best_price(tuple(counts))

