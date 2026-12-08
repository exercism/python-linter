from functools import lru_cache

BOOK_PRICE_CENTS = 800
DISCOUNT_PCT = {
    1: 100,
    2: 95,
    3: 90,
    4: 80,
    5: 75,
}


def total(basket):
    if not basket:
        return 0

    counts = [0] * 5
    for book in basket:
        if 1 <= book <= 5:
            counts[book - 1] += 1

    @lru_cache(maxsize=None)
    def min_cost(state):
        non_zero = [c for c in state if c > 0]
        if not non_zero:
            return 0

        best = float("inf")
        max_group_size = len(non_zero)

        for group_size in range(1, max_group_size + 1):
            indexed = sorted(
                enumerate(state),
                key=lambda item: (-item[1], item[0]),
            )
            next_counts = list(state)
            for idx, _ in indexed[:group_size]:
                next_counts[idx] -= 1

            next_state = tuple(sorted(next_counts, reverse=True))
            group_cost = (
                group_size * BOOK_PRICE_CENTS * DISCOUNT_PCT[group_size] // 100
            )
            candidate = group_cost + min_cost(next_state)
            if candidate < best:
                best = candidate

        return best

    initial_state = tuple(sorted(counts, reverse=True))
    return min_cost(initial_state)