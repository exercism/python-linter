from collections import Counter


def _number(n):
    return lambda dice: n * dice.count(n)


def _full_house(dice):
    counts = sorted(Counter(dice).values())
    return sum(dice) if counts == [2, 3] else 0


def _four_kind(dice):
    value, count = Counter(dice).most_common(1)[0]
    return 4 * value if count >= 4 else 0


YACHT = lambda dice: 50 if len(set(dice)) == 1 else 0
ONES = _number(1)
TWOS = _number(2)
THREES = _number(3)
FOURS = _number(4)
FIVES = _number(5)
SIXES = _number(6)
FULL_HOUSE = _full_house
FOUR_OF_A_KIND = _four_kind
LITTLE_STRAIGHT = lambda dice: 30 if sorted(dice) == [1, 2, 3, 4, 5] else 0
BIG_STRAIGHT = lambda dice: 30 if sorted(dice) == [2, 3, 4, 5, 6] else 0
CHOICE = sum


def score(dice, category):
    return category(dice)
