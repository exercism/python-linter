from math import sqrt
"""
Calculate the points scored in a single toss of a Darts game.
"""
def score(x, y):
    """
    Calculate the points scored in a single toss of a Darts game.
    """
    r = sqrt(x ** 2 + y ** 2)
    if 0 <= r <= 1:
        return 10
    if 1 < r <= 5:
        return 5
    if 5 < r <= 10:
        return 1
    return 0

print(score(-9, 9))