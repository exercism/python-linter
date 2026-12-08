# Score categories.
# Change the values as you see fit.
YACHT = 50
ONES = 1
TWOS = 2
THREES = 3
FOURS = 4
FIVES = 5
SIXES = 6
FULL_HOUSE = 7
FOUR_OF_A_KIND = 8
LITTLE_STRAIGHT = 9
BIG_STRAIGHT = 10
CHOICE = 11


def score(dice, category):
    dices = dict()
    for val in dice:
        dices.setdefault(val, 0)
        dices[val] += 1
        
    if category == ONES:
        if 1 in dices:
            return dices[1]
        return 0
    if category == TWOS:
        if 2 in dices:
            return 2 * dices[2]
        return 0
    if category == THREES:
        if 3 in dices:
            return 3 * dices[3]
        return 0
    if category == FOURS:
        if 4 in dices:
            return 4 * dices[4]
        return 0
    if category == FIVES:
        if 5 in dices:
            return 5 * dices[5]
        return 0
    if category == SIXES:
        if 6 in dices:
            return 6 * dices[6]
        return 0
    if category == CHOICE:
        return sum(dice)
    if category == LITTLE_STRAIGHT:
        if not 1 in dices or not 2 in dices or not 3 in dices or not 4 in dices or not 5 in dices:
            return 0
        return 30
    if category == BIG_STRAIGHT:
        if not 2 in dices or not 3 in dices or not 4 in dices or not 5 in dices or not 6 in dices:
            return 0
        return 30
    if category == YACHT:
        val1, val2, val3, val4, val5 = dice
        if val1 == val2 == val3 == val4 == val5:
            return 50
        return 0
    if category == FULL_HOUSE:
        if 2 in dices.values() and 3 in dices.values():
            return sum(dice)
        return 0
    if category == FOUR_OF_A_KIND:
        if 4 in dices.values() or 5 in dices.values():
            for num in dices:
                if dices[num] == 4 or dices[num] == 5:
                    return num * 4
        return 0
        
    
        
