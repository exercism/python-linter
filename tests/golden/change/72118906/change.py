def find_fewest_coins_rec(coins, target, max_depth):
    solutions = []

    for index, coin in enumerate(reversed(coins)):
        remaining = target - coin

        if remaining == 0:
            return  [(coin,)]

        allowed_coins = coins[:len(coins) - 1 - index] + [coin]

        if remaining > 0:
            if max_depth <= 0:
                break

            sub_solutions = find_fewest_coins_rec(allowed_coins, remaining, max_depth - 1)

            for solution in sub_solutions:
                candidate = solution + (coin,)

                if sum(candidate) == target:
                    solutions.append(candidate)

                    if len(candidate) < max_depth:
                        max_depth = len(candidate)

    return solutions


def find_fewest_coins(coins, target):
    if target < 0:
        raise ValueError("target can't be negative")

    if target == 0:
        return []

    solutions = find_fewest_coins_rec(coins, target, target)

    if not solutions:
        raise ValueError("can't make target with given coins")

    return list(min(solutions, key=len))


