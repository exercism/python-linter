"""Module providing functions determining triangle type."""

def equilateral(sides):
    """returns True if triangle is equilateral"""
    [side1,side2,side3] = sides
    if is_triangle(sides):
        if side1 == side2 == side3:
            return True
    return False

def isosceles(sides):
    """returns True if triangle is isosceles"""
    [side1,side2,side3] = sides
    if is_triangle(sides):
        if side1 == side2 or side1 == side3 or side2 == side3:
            return True
    return False


def scalene(sides):
    """returns True if triangle is scalene"""
    [side1,side2,side3] = sides
    if is_triangle(sides):
        if side1 != side2 and side1 != side3 and side2 != side3:
            return True
    return False

def is_triangle(sides):
    """returns True if triangle is indeed a triangle"""
    [side1,side2,side3] = sides
    if (
        side1 > 0
        and side2 > 0
        and side3 > 0
        and side1 + side2 >= side3
        and side2 + side3 >= side1
        and side1 + side3 >= side2
    ):
        return True

    return False