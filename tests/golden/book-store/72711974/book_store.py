"""Function to calculate the lowest possible price for a shopping basket of books with tiered discounts."""

from collections import Counter


def total(basket):
    """Calculate the minimum price for a basket of books applying maximum possible discounts.

    Parameters:
        basket (list[int]): A list of book identifiers (e.g., [1, 1, 2, 3, ...]).

    Returns:
        int | float: The minimum total price in cents or dollars.
    """
    if not basket:
        return 0

    # Count the frequencies of each book
    counts = list(Counter(basket).values())

    # Discount multipliers as percentages (800 cents * multiplier)
    # 1 book: 1.0 (800 cents)
    # 2 books: 0.95 (760 cents each)
    # 3 books: 0.90 (720 cents each)
    # 4 books: 0.80 (640 cents each)
    # 5 books: 0.75 (600 cents each)
    prices = [0, 800, 2 * 800 * 0.95, 3 * 800 * 0.9, 4 * 800 * 0.8, 5 * 800 * 0.75]

    def calculate_min_price(book_counts):
        # Sort counts descending so we always try to form larger sets first
        book_counts = sorted([c for c in book_counts if c > 0], reverse=True)
        if not book_counts:
            return 0

        min_cost = float("inf")

        # Try forming sets of size k from 5 down to 1
        # To handle the 5+3 vs 4+4 optimization, we check combinations or memoize
        memo = {}

        def get_min(counts_tuple):
            if not counts_tuple:
                return 0
            if counts_tuple in memo:
                return memo[counts_tuple]

            current_min = float("inf")
            # Try all possible set sizes k from min(5, len(counts_tuple)) down to 1
            n_distinct = len(counts_tuple)
            for k in range(min(5, n_distinct), 0, -1):
                # Form a set of size k by taking 1 from the top k counts
                new_counts = list(counts_tuple)
                for i in range(k):
                    new_counts[i] -= 1
                
                cost = prices[k] + get_min(tuple(sorted([c for c in new_counts if c > 0], reverse=True)))
                if cost < current_min:
                    current_min = cost

            memo[counts_tuple] = current_min
            return current_min

        return get_min(tuple(book_counts))

    return calculate_min_price(counts)