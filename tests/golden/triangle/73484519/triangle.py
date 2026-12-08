def is_zero(sides):
    for i in sides:
        if i==0:
            return True
        else:
            pass
    return False

def first_inequality_violation(sides):
    return False if ((sides[0] + sides[1]) >= sides[2]) and (sides[0] + sides[2] >= sides[1]) and (sides[1] + sides[2] >= sides[0]) else True

def equilateral(sides):
    if is_zero(sides):
        return False
    else:
        return True if (sides[0] == sides[1]) and (sides[0] == sides[2]) and (sides[1] == sides[2]) else False
        
def isosceles(sides):
    if is_zero(sides) or first_inequality_violation(sides):
        return False
    else:
        return True if (sides[0] == sides[1]) or (sides[0] == sides[2]) or (sides[1] == sides[2]) else False

def scalene(sides):
    if is_zero(sides) or first_inequality_violation(sides):
        return False
    else:
        return True if (sides[0] != sides[1]) and (sides[0] != sides[2]) and (sides[1] != sides[2]) else False
