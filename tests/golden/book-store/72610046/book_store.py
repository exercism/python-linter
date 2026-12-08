from collections import Counter


def total(basket):
    if not basket:
        return 0

    # Count the frequency of each book
    counts = list(Counter(basket).values())

    # Discount percentages mapping for group sizes 1 to 5
    discounts = [0, 0, 0.05, 0.10, 0.20, 0.25]

    def calculate_min_price(book_counts):
        counts_sorted = sorted([c for c in book_counts if c > 0], reverse=True)
        
        if not counts_sorted:
            return 0.0

        min_total_price = float("inf")
        max_group_size = len(counts_sorted)

        for group_size in range(min(5, max_group_size), 0, -1):
            next_counts = list(counts_sorted)
            for i in range(group_size):
                next_counts[i] -= 1

            group_price = group_size * 8 * (1 - discounts[group_size])
            total_price = group_price + calculate_min_price(next_counts)

            if total_price < min_total_price:
                min_total_price = total_price

        return min_total_price

    # Multiply by 100 to convert dollars to cents to match the test expectations
    return int(round(calculate_min_price(counts) * 100))