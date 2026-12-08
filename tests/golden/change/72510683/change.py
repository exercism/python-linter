def find_fewest_coins(coins: list[int], target: int) -> list[int]:
    if target < 0: raise ValueError("target can't be negative")
    if target == 0: return []

    all_cmbnts: list[int] = all_coin_combinations(coins, target, 0, target)
    if all_cmbnts == []: raise ValueError("can't make target with given coins")
    return sorted(min(all_cmbnts, key=len))


def all_coin_combinations(coins: list[int], target: int, recursion: int, min_change: int) -> list[int]:
    if recursion >= min_change: return [] # if a shorter combination is already found

    coins.sort(reverse=True)
    cmbnts: list[list[int]] = []

    for ndx, coin in enumerate(coins): # iterates trough every coin starting with the highest
        if coin == target:
            cmbnts.append([coin])
        
        if coin >= target:
            continue

        for cmbnt in all_coin_combinations(coins[ndx:], target - coin, recursion+1, min_change):
            cmbnts.append([coin] + cmbnt)
            if len(cmbnt) < min_change: min_change = len(cmbnt) # shorter combination

    return cmbnts
