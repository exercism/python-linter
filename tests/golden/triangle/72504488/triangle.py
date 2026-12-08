"""Functions to check triangle type"""
def equilateral(sides:list)->bool:
    if pass_triangle_equality_and_positive_length(sides=sides):
        first_side=sides[0]
        if all([side==first_side for side in sides]):
            return True
        return False
    return False

def isosceles(sides:list)->bool:
    if pass_triangle_equality_and_positive_length(sides=sides):
        a,b,c=sides
        if a==b or a==c or b==c:
            return True
    return False


def scalene(sides:list)->bool:
    if pass_triangle_equality_and_positive_length(sides=sides):
        a,b,c=sides
        if a!=b and a!=c and b!=c:
            return True
    return False

def pass_triangle_equality_and_positive_length(sides:list)->bool:
    positive_sides=all([length>0 for length in sides])
    a,b,c=sides
    if a+b>=c and b+c>=a and a+c>=b and a>0 and positive_sides:
        return True
    return False
