"""This is a script to play a yacht game."""

# Score categories.
# Change the values as you see fit.
YACHT = "YACHT"
ONES = "ONES"
TWOS = "TWOS"
THREES = "THREES"
FOURS = "FOURS"
FIVES = "FIVES"
SIXES = "SIXES"
FULL_HOUSE = "FULL_HOUSE"
FOUR_OF_A_KIND = "FOUR_OF_A_KIND"
# These tests are auto-generated with test data from:
# https://github.com/exercism/problem-specifications/tree/main/exercises/yacht/canonical-data.json
# File last updated on 2023-07-19
import unittest
import yacht

LITTLE_STRAIGHT = "LITTLE_STRAIGHT"
BIG_STRAIGHT = "BIG_STRAIGHT"
CHOICE = "CHOICE"

def score(dice, category):
    """This function assess the category in the game and gives the result."""
    if category == "ONES":
        return dice.count(1) * 1
    elif category == "TWOS":
        return dice.count(2) * 2
    elif category == "THREES":
        return dice.count(3) * 3
    elif category == "FOURS":
        return dice.count(4) * 4
    elif category == "FIVES":
        return dice.count(5) * 5
    elif category == "SIXES":
        return dice.count(6) * 6
    elif category == "FULL_HOUSE":
        counts = sorted(dice.count(num) for num in set(dice))
        return sum(dice) if counts == [2, 3] else 0
    elif category == "FOUR_OF_A_KIND":
        for num in set(dice):
            if dice.count(num) >= 4:
                return num * 4
        return 0
    elif category == "LITTLE_STRAIGHT":
        return 30 if set(dice) == {1, 2, 3, 4, 5} else 0
    elif category == "BIG_STRAIGHT":
        return 30 if set(dice) == {2, 3, 4, 5, 6} else 0
    elif category == "CHOICE":
        return sum(dice)
    elif category == "YACHT":
        return 50 if len(set(dice)) == 1 else 0
    return 0
