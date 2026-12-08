def total(basket):
    pass


from functools import lru_cache

# Price in cents for a group of n different books
GROUP_PRICE = {1: 800, 2: 1520, 3: 2160, 4: 2560, 5: 3000}


@lru_cache(maxsize=None)
def _cheapest(counts):
    """Lowest price for copies-per-title counts, sorted descending, no zeros."""
    if not counts:
        return 0

    best = None
    for size in range(1, len(counts) + 1):
        # A group of `size` different titles takes one copy from each of the
        # `size` titles with the most copies left.
        remaining = list(counts)
        for i in range(size):
            remaining[i] -= 1
        rest = tuple(sorted((c for c in remaining if c > 0), reverse=True))
        price = GROUP_PRICE[size] + _cheapest(rest)
        if best is None or price < best:
            best = price
    return best


def total(basket):
    counts = {}
    for book in basket:
        counts[book] = counts.get(book, 0) + 1
    return _cheapest(tuple(sorted(counts.values(), reverse=True)))