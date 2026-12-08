def valide(sides):
    a,b,c = sides

    if a == 0 or b == 0 or c == 0 or (a+b) < c or (a+c) < b or (b+c) < a:
        return False
    else:
        return True



def equilateral(sides):
    
    if not valide(sides):
        return False
    
    a,b,c = sides
    return a == b == c


def isosceles(sides):
    if not valide(sides):
        return False
    
    a,b,c = sides

    if a == b == c:
        return False
    elif (a == b) and (a != c):
        return True
    elif (b == c) and (a != a):
        return True
    elif (a == b) and (a != b):
        return True


def scalene(sides):
    if not valide(sides):
        return False

    a,b,c = sides

    if a == b or a == c or b == c:
        return False
    else:
        return True