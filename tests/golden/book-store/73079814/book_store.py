
from functools import lru_cache


def total(basket):

    books = [0, 0, 0, 0, 0]

    for book in basket:
        books[book - 1] += 1

    discounts = {
        1: 0,
        2: 5,
        3: 10,
        4: 20,
        5: 25
    }

    @lru_cache(None)
    def calculate(books):

        if sum(books) == 0:
            return 0

        best_price = float("inf")

        # Try every possible group of different books
        for mask in range(1, 32):

            new_books = list(books)
            group_size = 0
            valid = True

            for i in range(5):

                if mask & (1 << i):

                    if new_books[i] == 0:
                        valid = False
                        break

                    new_books[i] -= 1
                    group_size += 1

            if valid:

                price = group_size * 800 * (
                    100 - discounts[group_size]
                ) // 100

                price += calculate(tuple(new_books))

                if price < best_price:
                    best_price = price

        return best_price

    return calculate(tuple(books))
