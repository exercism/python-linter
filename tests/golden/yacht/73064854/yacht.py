from collections.abc import Callable, Sequence
from typing import TypeAlias

Dice: TypeAlias = Sequence[int]
Category: TypeAlias = Callable[[Dice], int]

YACHT: Category = lambda dice: 50 if all([dice[0] == die for die in dice]) else 0

ONES: Category = lambda dice: dice.count(1)

TWOS: Category = lambda dice: 2 * dice.count(2)

THREES: Category = lambda dice: 3 * dice.count(3)

FOURS: Category = lambda dice: 4 * dice.count(4)

FIVES: Category = lambda dice: 5 * dice.count(5)

SIXES: Category = lambda dice: 6 * dice.count(6)

FULL_HOUSE: Category = lambda dice: (
    sum(dice) if sorted([dice.count(die) for die in set(dice)]) == [2, 3] else 0
)

FOUR_OF_A_KIND: Category = lambda dice: (
    max(set(dice), key=dice.count) * 4
    if sorted([dice.count(die) for die in set(dice)])[-1] >= 4
    else 0
)

LITTLE_STRAIGHT: Category = lambda dice: 30 if (sorted(dice) == [1, 2, 3, 4, 5]) else 0

BIG_STRAIGHT: Category = lambda dice: 30 if (sorted(dice) == [2, 3, 4, 5, 6]) else 0

CHOICE = sum


def score(dice: Dice, category: Category):
    return category(dice)
