from collections import Counter
from functools import cache


def total(basket):
    book_price = 800
    # Discount rates mapped by the size of unique groups
    discounts = {1: 0.0, 2: 0.05, 3: 0.10, 4: 0.20, 5: 0.25}

    # Count frequencies of each book type (e.g., categories 1 through 5)
    counts = tuple(sorted(Counter(basket).values(), reverse=True))

    @cache
    def get_min_price(book_counts):
        if not book_counts or book_counts[0] == 0:
            return 0

        min_price = float('inf')

        # Try forming groups of size k from 1 up to 5
        for k in range(1, min(5, len(book_counts)) + 1):
            if book_counts[k - 1] == 0:
                break
            
            # Form a group of size k by taking 1 from the first k counts
            new_counts = list(book_counts)
            for i in range(k):
                new_counts[i] -= 1
            
            # Sort again to keep counts normalized for memoization
            normalized_counts = tuple(sorted([c for c in new_counts if c > 0], reverse=True))
            
            # Cost of this group minus its discount + recursive cost of the rest
            group_cost = k * book_price * (1.0 - discounts[k])
            total_cost = group_cost + get_min_price(normalized_counts)
            
            if total_cost < min_price:
                min_price = total_cost

        return min_price

    return int(get_min_price(counts))