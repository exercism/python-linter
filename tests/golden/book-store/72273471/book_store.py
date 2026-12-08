def total(basket):
    if not basket:
        return 0

    # Count frequencies of each book (1 through 5)
    counts = [0] * 5
    for book in basket:
        counts[book - 1] += 1

    # Cost of groups of size 1 to 5 in cents:
    # Size 1: 1 * 800 * 1.00 = 800
    # Size 2: 2 * 800 * 0.95 = 1520
    # Size 3: 3 * 800 * 0.90 = 2160
    # Size 4: 4 * 800 * 0.80 = 2560
    # Size 5: 5 * 800 * 0.75 = 3000
    group_costs = [0, 800, 1520, 2160, 2560, 3000]

    memo = {}

    def calculate_min_price(book_counts):
        key = tuple(sorted(book_counts, reverse=True))
        if key == (0, 0, 0, 0, 0):
            return 0
        if key in memo:
            return memo[key]

        min_cost = float('inf')

        active_books = [i for i, c in enumerate(book_counts) if c > 0]

        def get_subsets(lst):
            if not lst:
                return [[]]
            rest = get_subsets(lst[1:])
            return rest + [[lst[0]] + x for x in rest]

        all_subsets = get_subsets(active_books)
        for subset in all_subsets:
            size = len(subset)
            if size == 0:
                continue

            new_counts = list(book_counts)
            for b in subset:
                new_counts[b] -= 1

            cost = group_costs[size] + calculate_min_price(new_counts)
            if cost < min_cost:
                min_cost = cost

        memo[key] = min_cost
        return min_cost

    return calculate_min_price(counts)