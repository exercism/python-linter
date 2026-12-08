""" Calculate Score """
def score(x, y):
    """ Calculate Score """
    radius = (x ** 2 + y ** 2) ** 0.5
    points = { 1: 10, 5: 5, 10: 1 }
    for r_limit, point in points.items():
        if radius <= r_limit:
            return point
    else:
        return 0