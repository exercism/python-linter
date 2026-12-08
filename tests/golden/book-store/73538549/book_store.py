from collections import Counter
from functools import lru_cache

BOOK_PRICE_CENTS = 800

GROUP_COSTS_CENTS: dict[int, int] = {
    1: 1 * BOOK_PRICE_CENTS,                  # $8.00 each -> 800 cents
    2: int(2 * BOOK_PRICE_CENTS * 0.95),    # 5% off -> 1520 cents
    3: int(3 * BOOK_PRICE_CENTS * 0.90),    # 10% off -> 2160 cents
    4: int(4 * BOOK_PRICE_CENTS * 0.80),    # 20% off -> 2560 cents
    5: int(5 * BOOK_PRICE_CENTS * 0.75),    # 25% off -> 3000 cents
}


def total(basket: list[int]) -> int:
    """Calculate the lowest possible price (in cents) for a shopping basket of books."""
    if not basket:
        return 0

    counts = Counter(basket)
    initial_state = tuple(sorted(counts.values(), reverse=True))

    @lru_cache(maxsize=None)
    def min_cost(state: tuple[int, ...]) -> int:
        # Remove zero counts and normalize order so equivalent states share cache entries.
        active = tuple(sorted((c for c in state if c > 0), reverse=True))
        if not active:
            return 0

        best = float("inf")
        max_group_size = min(5, len(active))

        # Try forming every valid group of `size` distinct books (1 to max_group_size).
        for size in range(1, max_group_size + 1):
            next_counts = list(active)
            for i in range(size):
                next_counts[i] -= 1
            cost = GROUP_COSTS_CENTS[size] + min_cost(tuple(next_counts))
            if cost < best:
                best = cost

        return int(best)

    return min_cost(initial_state)