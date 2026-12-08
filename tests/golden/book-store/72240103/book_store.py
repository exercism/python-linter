from collections import Counter
from functools import lru_cache

# Cost per group size in cents
# 1 book: 800
# 2 books: 2 * 800 * 0.95 = 1520
# 3 books: 3 * 800 * 0.90 = 2160
# 4 books: 4 * 800 * 0.80 = 2560
# 5 books: 5 * 800 * 0.75 = 3000
GROUP_PRICES = {
    0: 0,
    1: 800,
    2: 1520,
    3: 2160,
    4: 2560,
    5: 3000
}

def total(basket: list[int]) -> int:
    """
    Calculates the minimum cost of the basket in cents,
    maximizing the available group discounts.
    """
    if not basket:
        return 0

    # Count frequencies of each unique book and keep non-zero counts sorted descending
    counts = sorted(Counter(basket).values(), reverse=True)
    
    # Pad out out to length 5 for uniform state representation
    while len(counts) < 5:
        counts.append(0)
        
    return _find_min_price(tuple(counts))

@lru_cache(maxsize=None)
def _find_min_price(counts: tuple[int, ...]) -> int:
    """Recursive helper with memoization to find the minimum price."""
    # Base case: if all book counts are zero, cost is zero
    if sum(counts) == 0:
        return 0
        
    # Determine the maximum possible size of a unique group we can form right now
    # (i.e. how many book types have a count greater than 0)
    max_group_size = sum(1 for c in counts if c > 0)
    
    min_price = float('inf')
    
    # Try forming every group size from 1 up to the max_group_size
    for size in range(1, max_group_size + 1):
        # Create a new mutable counts state list
        next_counts = list(counts)
        
        # Pull 1 book out of the first 'size' unique items available
        for i in range(size):
            next_counts[i] -= 1
            
        # Re-sort to maintain canonical descending structure for memoization efficiency
        next_counts.sort(reverse=True)
        
        # Calculate cost for this path branch choice
        current_price = GROUP_PRICES[size] + _find_min_price(tuple(next_counts))
        if current_price < min_price:
            min_price = current_price
            
    return int(min_price)
