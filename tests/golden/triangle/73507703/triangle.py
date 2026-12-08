def equilateral(sides):
    """
    The function checks if a triangle is equilateral
    """
    a, b, c = sides
    if a <= 0 or b <= 0 or c <= 0:
        return False
    if not (a + b >= c and b + c >= a and a + c >= b):
        return False
    return True if a == b and b == c else False


def isosceles(sides):
    """
    The function checks if a triangle is isosceles
    """
    a, b, c = sides
    if a <= 0 or b <= 0 or c <= 0:
        return False
    if not (a + b >= c and b + c >= a and a + c >= b):
        return False
    return True if (a == b or b == c or c == a) else False


def scalene(sides):
    """
    The function checks if a triangle is scalene
    """
    a, b, c = sides
    if a <= 0 or b <= 0 or c <= 0:
        return False # raise ValueError("all sides have to be greater than 0")
    if not (a + b >= c and b + c >= a and a + c >= b):
        return False # raise ValueError("this shape is not a triangle")
    return True if not equilateral(sides) and not isosceles(sides) else False
