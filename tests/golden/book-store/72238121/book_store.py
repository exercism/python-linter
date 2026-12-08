def total(basket):
    """
    Calculates the lowest possible price for a basket of books in cents,
    applying the best possible volume discounts.
    """
    if not basket:
        return 0

    # Count the frequency of each book (1 to 5)
    counts = [basket.count(i) for i in range(1, 6)]
    counts = [c for c in counts if c > 0]

    memo = {}

    def get_min_price(book_counts):
        counts_tuple = tuple(sorted(book_counts, reverse=True))
        if not any(counts_tuple):
            return 0
        if counts_tuple in memo:
            return memo[counts_tuple]

        min_cost = float('inf')
        non_zero_len = sum(1 for c in counts_tuple if c > 0)
        
        # Prices for groups in cents (800 cents = $8.00 per book)
        # 1 book: 800
        # 2 books: 1600 * 0.95 = 1520
        # 3 books: 2400 * 0.90 = 2160
        # 4 books: 3200 * 0.80 = 2560
        # 5 books: 4000 * 0.75 = 3000
        group_prices = {
            1: 800,
            2: 1520,
            3: 2160,
            4: 2560,
            5: 3000
        }

        for group_size in range(min(5, non_zero_len), 0, -1):
            next_counts = list(counts_tuple)
            for i in range(group_size):
                next_counts[i] -= 1
            
            group_cost = group_prices[group_size]
            total_cost = group_cost + get_min_price(next_counts)
            
            if total_cost < min_cost:
                min_cost = total_cost
                
        memo[counts_tuple] = min_cost
        return min_cost

    return get_min_price(counts)