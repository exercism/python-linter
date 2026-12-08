from collections import Counter

# Pre-calculate prices for sets of 1 to 5 books in cents to avoid float rounding issues
# Base price is 800 cents ($8.00)
PRICES = {
    0: 0,
    1: 800,               # 800 * 1.00
    2: 1520,              # 800 * 2 * 0.95
    3: 2160,              # 800 * 3 * 0.90
    4: 2560,              # 800 * 4 * 0.80
    5: 3000               # 800 * 5 * 0.75
}

def total(basket):
    """
    Calculates the minimum cost of a basket of books in cents.
    """
    if not basket:
        return 0
        
    # We only care about the frequencies of the books, not their actual titles/IDs.
    # We sort them descending so that (2, 1) and (1, 2) are treated as the same state.
    counts = Counter(basket)
    initial_state = tuple(sorted(counts.values(), reverse=True))
    
    # Dictionary to store previously calculated states to speed up recursion
    memo = {}
    
    def get_min_price(state):
        # Base case: no more books left to group
        if not state:
            return 0
            
        # Return memoized result if we've seen this exact configuration of books before
        if state in memo:
            return memo[state]
            
        min_price = float('inf')
        
        # Try forming a group of size `k` (from 1 up to the number of available different books)
        for group_size in range(1, len(state) + 1):
            
            # Form the new state by taking 1 book from the first `group_size` piles
            new_state = list(state)
            for i in range(group_size):
                new_state[i] -= 1
                
            # Clean up the state: remove piles that hit 0 and re-sort descending
            new_state = tuple(sorted((count for count in new_state if count > 0), reverse=True))
            
            # Recursively calculate the price of this grouping strategy
            price = PRICES[group_size] + get_min_price(new_state)
            
            if price < min_price:
                min_price = price
                
        # Store the best price for this state before returning
        memo[state] = min_price
        return min_price

    return get_min_price(initial_state)

# --- Example Usage ---
if __name__ == "__main__":
    # 2 copies of book 1, 2 copies of book 2, 2 of book 3, 1 of book 4, 1 of book 5
    example_basket = [1, 1, 2, 2, 3, 3, 4, 5]
    
    best_price_in_cents = total(example_basket)
    print(f"Optimal price: ${best_price_in_cents / 100:.2f}")