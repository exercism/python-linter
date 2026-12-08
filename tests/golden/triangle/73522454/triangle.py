def is_valid(sides):
    a,b,c = sides
    if a>0 and b>0 and c>0 and (a + b >= c and b + c >= a and a + c >= b):
        return True
    return False

def equilateral(sides):
    if is_valid(sides):
        if len(set(sides)) == 1:
            return True
        return False
    return False

def isosceles(sides):
    if is_valid(sides):
        if len(set(sides)) <= 2:
            return True
        return False
    return False
    
def scalene(sides):
    if is_valid(sides):
        if len(set(sides)) == len(sides):
            return True
        return False
    return False
