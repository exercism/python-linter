
def is_valid(sides):
    a, b, c = sorted(sides)
    return a > 0 and (a + b >= c)

def equilateral(sides):
    return is_valid(sides) and sides[0] == sides[1] == sides[2]

def isosceles(sides):
    return is_valid(sides) and (
        sides[0] == sides[1] or sides[2] == sides[0] or sides[2] == sides[1]
    )
x
def scalene(sides):
    return is_valid(sides) and (
        sides[0] != sides[1] and sides[2] != sides[0] and sides[2] != sides[1]
    )
