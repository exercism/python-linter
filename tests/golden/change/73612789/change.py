"""Find the smallest set of coins that makes a target amount."""


def find_fewest_coins(coins, target):
    """Return the fewest coins that add up to target."""
    if target < 0:
        raise ValueError("target can't be negative")

    best_counts = [0] + [float("inf")] * target
    last_coin = [None] * (target + 1)

    for amount in range(1, target + 1):
        for coin in coins:
            if coin > 0 and coin <= amount:
                candidate_count = best_counts[amount - coin] + 1
                if candidate_count < best_counts[amount]:
                    best_counts[amount] = candidate_count
                    last_coin[amount] = coin

    if best_counts[target] == float("inf"):
        raise ValueError("can't make target with given coins")

    result = []
    amount = target
    while amount:
        coin = last_coin[amount]
        result.append(coin)
        amount -= coin

    return sorted(result)