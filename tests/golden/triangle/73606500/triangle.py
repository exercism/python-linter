def equilateral(sides):
    if(is_triangles(sides)):
        if all(valeur == sides[0] for valeur in sides):
            return True
        return False
    return False

def isosceles(sides):
    if(is_triangles(sides)):
        a,b,c = sides
        print("on est dans iso")
        return any ([a == b, b == c, a == c])
    return False


def scalene(sides):
    if is_triangles(sides):
        a,b,c = sides
        return all([a != b, b != c, a != c])
    return False

def is_triangles(sides):
    if len(sides) != 3:
        return False
    a, b, c = sides
    
    if(any([a == 0, b == 0, c == 0])):
        return False

    for side in sides:
        if side <= 0:
            return False


        
    if a + b >= c and a + c >= b and b + c >= a: 
        return True
    else:
        return False

scalene([4,4,4])