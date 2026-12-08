import math

def score(x, y):
    rez = math.sqrt(x**2 + y**2)
    rules = {1:10, 5:5, 10: 1}
    for dist, points in rules.items():
        if rez <= dist:
            return points
    return 0

    
    if dist <= 1:
        points = 10
    elif dist <= 5:
        points = 5
    elif dist <= 10:
        points = 1
    else: 
        points = 0
    return points 
