from collections import Counter

def total(basket):
    """
    Calculates the lowest possible price for a basket of books in cents.
    
    :param basket: List of integers representing books
    :return: Total price as an integer in cents
    """
    # Total price rules mapped out directly in cents (e.g. $8.00 -> 800)
    GROUP_PRICES = {
        0: 0,
        1: 800,   # 1 book  @ $8.00 each
        2: 1520,  # 2 books @ $7.60 each  (5% off)
        3: 2160,  # 3 books @ $7.20 each  (10% off)
        4: 2560,  # 4 books @ $6.40 each  (20% off)
        5: 3000   # 5 books @ $6.00 each  (25% off)
    }
    
    memo = {}
    
    def get_min_price(counts):
        # Normalize: drop zero counts and sort descending to maximize cache hits
        counts = tuple(sorted([c for c in counts if c > 0], reverse=True))
        
        if not counts:
            return 0
        if counts in memo:
            return memo[counts]
            
        distinct_books = len(counts)
        min_price = float('inf')
        
        # Explore forming groups of all valid sizes
        for size in range(1, distinct_books + 1):
            next_counts = list(counts)
            for i in range(size):
                next_counts[i] -= 1
                
            current_combination_price = GROUP_PRICES[size] + get_min_price(next_counts)
            if current_combination_price < min_price:
                min_price = current_combination_price
                
        memo[counts] = min_price
        return min_price

    # Generate initial frequencies
    initial_counts = list(Counter(basket).values())
    
    return get_min_price(initial_counts)
