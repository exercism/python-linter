"""Three functions to determine if a triangle is equilateral, isosceles or scalene given its sides"""

def equilateral(sides):
    """Checks if a triangle is equilateral, it has all three sides the same.
 
    Parameters:
        sides (list[int]): A list containing each side of the triangle.
 
    Returns:
        bool: True if it is equilateral otherwise False.
 
    Function that takes the sides of the triangle and checks the equality of each one against the other.
    """
    if (sides[0] + sides[1] + sides[2] <= 0) or (sides[0] + sides[1] < sides[2]) or (sides[1] + sides[2] < sides[0]) or (sides[0] + sides[2] < sides[1]):
        ValueError("This is not a triangle")
        return False
    return sides[0] == sides[1] and  sides[1] == sides[2]


def isosceles(sides):
    """Checks if a triangle is isosceles, it has at least two sides the same.
 
    Parameters:
        sides (list[int]): A list containing each side of the triangle.
 
    Returns:
        bool: True if it is isosceles otherwise False.
 
    Function that takes the sides of the triangle and checks the equality of at least two of them.
    """
    if (sides[0] + sides[1] + sides[2] <= 0) or (sides[0] + sides[1] < sides[2]) or (sides[1] + sides[2] < sides[0]) or (sides[0] + sides[2] < sides[1]):
        ValueError("This is not a triangle")
        return False
    return sides[0] == sides[1] or  sides[1] == sides[2] or sides[0] == sides[2]


def scalene(sides):
    """Checks if a triangle is scalene, it has at least two sides the same.
 
    Parameters:
        sides (list[int]): A list containing each side of the triangle.
 
    Returns:
        bool: True if it is scalene otherwise False.
 
    Function that takes the sides of the triangle and checks that all three are different.
    """
    if (sides[0] + sides[1] + sides[2] <= 0) or (sides[0] + sides[1] < sides[2]) or (sides[1] + sides[2] < sides[0]) or (sides[0] + sides[2] < sides[1]):
        ValueError("This is not a triangle")
        return False
    return not sides[0] == sides[1] and not sides[0] == sides[2] and not sides[2] == sides[1]
