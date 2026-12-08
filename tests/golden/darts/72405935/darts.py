from math import *

def score(x, y):
    landing_radius = sqrt(x**2 + y**2)

    if landing_radius > 10:
        return 0
    if 5 < landing_radius <= 10:
        return 1
    if 1< landing_radius <= 5:
        return 5
    return 10
