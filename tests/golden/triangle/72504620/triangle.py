"""Functions to check triangle type"""
def equilateral(sides:list)->bool:
    """check if triangle is equilateral

    Args:
        sides (list): List containing length of 3 sides

    Returns:
        bool: True if equilateral False if not or invalid
    """
    if pass_triangle_equality_and_positive_length(sides=sides):
        first_side=sides[0]
        if all(side==first_side for side in sides):
            return True
        return False
    return False

def isosceles(sides:list)->bool:
    """check if triangle is isoceles

    Args:
        sides (list): List containing length of 3 sides

    Returns:
        bool: True if isoceles False if not or invalid
    """
    if pass_triangle_equality_and_positive_length(sides=sides):
        a_side,b_side,c_side=sides
        if a_side==b_side or a_side==c_side or b_side==c_side:
            return True
    return False


def scalene(sides:list)->bool:
    """check if triangle is scalene

    Args:
        sides (list): List containing length of 3 sides

    Returns:
        bool: True if scalene False if not or invalid
    """
    if pass_triangle_equality_and_positive_length(sides=sides):
        a_side,b_side,c_side=sides
        if a_side!=b_side and a_side!=c_side and b_side!=c_side:
            return True
    return False

def pass_triangle_equality_and_positive_length(sides:list)->bool:
    """check if the triangle pass the triangle inequality and each side has positive length

    Args:
        sides (list): List containing length of 3 sides

    Returns:
        bool: True if pass the triangle inequality and each side has positive length False otherwise
    """
    positive_sides=all([length>0 for length in sides])
    a_side,b_side,c_side=sides
    if a_side+b_side>=c_side and b_side+c_side>=a_side and a_side+c_side>=b_side and a_side>0 and positive_sides:
        return True
    return False
