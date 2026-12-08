"""Module to obtain the change"""

def find_fewest_coins(coins, target):
    """function to obtain the change"""
    if target == 0:
        return []

    if target <= 0:
        raise ValueError("target can't be negative")

    if target < min(coins):
        raise ValueError("can't make target with given coins")
        
    coins = sorted(coins)
    
    # Queue stores: (current_remaining target, list_of_coins_used_so_far)
    queue = [(target, [])]
    visited =  {target}
    
    for remnant, path in queue:
        for coin in coins:
            if remnant - coin == 0:
                # returns the final list with the change
                return sorted(path + [coin])
            elif remnant - coin > 0 and (remnant - coin) not in visited:
                #else keep iterating and adding possibilities
                visited.add(remnant - coin)
                queue.append((remnant - coin, path + [coin]))
                
    raise ValueError("can't make target with given coins")