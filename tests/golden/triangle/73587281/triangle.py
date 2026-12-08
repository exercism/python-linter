def equilateral(sides):
    first = sides[0]
    for s in sides:
        if first != s or s <=0:
            return False
    return True
    
def isosceles(sides):
    if is_triangle(sides):
        return sides[0] == sides[1] or sides[0] == sides[2] or sides[1] == sides[2]
    return False

def scalene(sides):
    if is_triangle(sides):
        return sides[0] != sides[1] and sides[0] != sides[2] and sides[1] != sides[2]
    return False

def is_triangle(sides):
    tmp_sides = sides.copy()
    for s in tmp_sides:
        if s<=0:
            return False

    first_min = min(tmp_sides)
    tmp_sides.remove(first_min)
    second_min = min(tmp_sides)
    tmp_sides.remove(second_min)

    return first_min+second_min>tmp_sides[0]