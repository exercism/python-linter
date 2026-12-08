# Score categories.
# Change the values as you see fit.
YACHT = 'yacht'
ONES = 1
TWOS = 2
THREES = 3
FOURS = 4
FIVES = 5
SIXES = 6
FULL_HOUSE = 'full_house'
FOUR_OF_A_KIND = 'four_of_a_kind'
LITTLE_STRAIGHT = 'little_straight'
BIG_STRAIGHT = 'big_straight'
CHOICE = 'choice'


def score(dice, category):
    if category == YACHT and len(set(dice)) == 1:
        return 50
        
    if category == FOUR_OF_A_KIND:
        for die in set(dice):
            if dice.count(die) >= 4:
                return die * 4
        
    if category == FULL_HOUSE and len(set(dice)) == 2:
        if not any(dice.count(die) >= 4 for die in set(dice)):
            return sum(dice)
    
    if category in [ONES,TWOS,THREES,FOURS,FIVES,SIXES]:
        return category * dice.count(category)

    if category == LITTLE_STRAIGHT and sorted(dice) == list(range(1,6)):
        return 30
    if category == BIG_STRAIGHT and sorted(dice) == list(range(2,7)):
        return 30

    if category == CHOICE:
        return sum(dice)
    
    return 0

def count_numbers(dice):
    pass
    
    
        
