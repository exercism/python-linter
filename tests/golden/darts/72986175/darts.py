""" Calculate Score """
def score(x_point, y_point):
    """ Calculate Score """
    radius = (x_point ** 2 + y_point ** 2) ** 0.5
    points = { 1: 10, 5: 5, 10: 1 }
    for r_limit, point in points.items():
        if radius <= r_limit:
            return point
    else:
        return 0