def equilateral(sides):
    return is_valid_triangle(sides) and len(set(sides)) == 1


def isosceles(sides):
    return is_valid_triangle(sides) and len(set(sides)) <= 2


def scalene(sides):
    return is_valid_triangle(sides) and len(set(sides)) == 3

def is_valid_triangle(sides):
    peremiter = sum(sides)
    return all([side > 0 and peremiter - side > side for side in sides])