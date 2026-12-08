from collections import Counter
from functools import lru_cache

# Cost per single book in cents (or base units) to avoid float precision issues
PER_BOOK = 800

# Cost of groups with different numbers of unique books, factoring in discounts:
# 1 book: 0% discount -> 800
# 2 books: 5% discount -> 1520
# 3 books: 10% discount -> 2160
# 4 books: 20% discount -> 2560
# 5 books: 25% discount -> 3000
PER_GROUP = {
    1: 800,
    2: 1520,
    3: 2160,
    4: 2560,
    5: 3000,
}


@lru_cache(maxsize=1024)
def _recursive_total(books: tuple) -> int:
    """Recurse to find the best discounted price for a sorted tuple of books."""
    if not books:
        return 0

    volumes = Counter(books)
    num_books = len(books)
    num_volumes = len(volumes)

    # Optimization: if all remaining books are the same volume, no discount applies
    if num_volumes == 1:
        return num_books * PER_BOOK

    # Optimization: if all books are unique, group them together for max discount
    if num_books == num_volumes:
        return PER_GROUP[num_books]

    # Try forming groups of different sizes starting from the largest possible down to 2
    min_price = num_books * PER_BOOK
    for size in range(num_volumes, 1, -1):
        # Remove one copy of the 'size' most common books to form a discount group
        group = volumes - Counter(k for k, _ in volumes.most_common(size))
        group_books = tuple(sorted(group.elements()))
        
        # Calculate price of current group + optimal price of the rest
        price = PER_GROUP[size] + _recursive_total(group_books)
        if price < min_price:
            min_price = price

    return min_price


def total(basket: list) -> int:
    """Calculate the best discounted price for a list of books."""
    if not basket:
        return 0
    return _recursive_total(tuple(sorted(basket)))