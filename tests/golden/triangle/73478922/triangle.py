def equilateral(sides):
    if valide_side(sides)[0] == True:
        if valide_side(sides)[1] == valide_side(sides)[2] and valide_side(sides)[2] == valide_side(sides)[3]:
            return True
        else: 
            return False
    else: 
        return False


def isosceles(sides):

    if valide_side(sides)[0] == True:
        if valide_side(sides)[1] == valide_side(sides)[2] or valide_side(sides)[2] == valide_side(sides)[3] or valide_side(sides)[3] == valide_side(sides)[1]:
            return True
        else:
            return False
    else: 
        return False


def scalene(sides):

    if valide_side(sides)[0] == True:
        if valide_side(sides)[1] != valide_side(sides)[2] and valide_side(sides)[2] != valide_side(sides)[3] and valide_side(sides)[1] != valide_side(sides)[3]:
            return True
        else:
            return False
    else:
        return False

def valide_side(sides):
    
    a = sides[0]
    b = sides[1]
    c = sides[2]
    
    if a > 0 and b > 0 and c > 0 and (a + b >= c and b + c >= a and a + c >= b):
        return True, a, b, c
    else:
        return False, a, b, c