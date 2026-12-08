# Score categories.
# Change the values as you see fit.
from collections import Counter


YACHT = "yacht"
ONES = "ones"
TWOS = "twos"
THREES = "threes"
FOURS = "fours"
FIVES = "fives"
SIXES = "sixes"
FULL_HOUSE = "full house"
FOUR_OF_A_KIND = "four of a kind"
LITTLE_STRAIGHT = "little straight"
BIG_STRAIGHT = "big straight"
CHOICE = "choice"


def score(dice, category):
    if category==YACHT:
        if len(set(dice)) == 1:
            return 50
        return 0
    elif category==ONES:
        return sum(num for num in dice if num == 1)
    elif category==TWOS:
        return Counter(dice)[2]*2
    elif category==THREES:
        return Counter(dice)[3]*3
    elif category==FOURS:
        return Counter(dice)[4]*4
    elif category==FIVES:
        return Counter(dice)[5]*5
    elif category==SIXES:
        return Counter(dice)[6]*6
    elif category==FULL_HOUSE:
        counts = Counter(dice).values()
        return sum(dice) if sorted(counts)==[2,3] else 0
    elif category == FOUR_OF_A_KIND:
        for key, values in Counter(dice).items():
            if values >= 4:
                return key * 4
        return 0
    elif category==LITTLE_STRAIGHT:
        return 30 if sorted(dice)==[i for i in range(1,6)] else 0
    elif category==BIG_STRAIGHT:
        dice = sorted(dice)
        return 30 if all(dice[i]+1==dice[i+1] for i in range(4)) and dice[0] !=1 else 0
    elif category==CHOICE:
        return sum(dice)
    return None
        
        
