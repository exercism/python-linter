


from itertools import combinations


def total(basket):

    counts = [0, 0, 0, 0, 0]

    for book in basket:
        counts[book - 1] += 1

    prices = [800, 1520, 2160, 2560, 3000]

    memo = {}

    def calculate(counts):

        counts = tuple(counts)

        if counts == (0, 0, 0, 0, 0):
            return 0

        if counts in memo:
            return memo[counts]

        minimum = float("inf")

        # Find all books currently available
        available = []

        for i in range(5):
            if counts[i] > 0:
                available.append(i)

        # Try every possible group size
        for size in range(1, len(available) + 1):

            # Try every combination of books
            for group in combinations(available, size):

                new_counts = list(counts)

                for i in group:
                    new_counts[i] -= 1

                cost = prices[size - 1] + calculate(new_counts)

                if cost < minimum:
                    minimum = cost

        memo[counts] = minimum

        return minimum

    return calculate(counts)
