from collections import Counter

def total(basket):
    GROUP_PRICES = {0: 0, 1: 800, 2: 1520, 3: 2160, 4: 2560, 5: 3000}
    
    memo = {}
    
    def get_minimum_cents(counts):
        counts = tuple(sorted([c for c in counts if c > 0], reverse=True))
        if not counts:
            return 0
        if counts in memo:
            return memo[counts]
        
        min_cost = float('inf')
        for size in range(1, len(counts) + 1):
            next_counts = list(counts)
            for i in range(size):
                next_counts[i] -= 1
                
            cost = GROUP_PRICES[size] + get_minimum_cents(next_counts)
            if cost < min_cost:
                min_cost = cost
                
        memo[counts] = min_cost
        return min_cost

    initial_counts = list(Counter(basket).values())
    
    return get_minimum_cents(initial_counts)
