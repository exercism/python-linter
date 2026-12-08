def is_triangle (sides):
    a, b, c = sides
    return a != 0 and b !=0 and c != 0 and a + b >= c and b + c >= a and a + c >= b
        




def equilateral(sides):
    a, b, c = sides
    if a + b >= c and b + c >= a and a + c >= b in (a, b, c):
        if a == b == c:
            equilateral = True
        else:
            equilateral = False
    else:
         equilateral = False   
  
    return is_triangle(sides) and equilateral


def isosceles(sides):
    a, b, c = sides    
    if a + b >= c and b + c >= a and a + c >= b in (a, b, c):
        if a == b or b == c or a == c:
            isosceles = True
        else:
            isosceles = False
    else:
        isosceles = False
            
    return is_triangle(sides) and isosceles


def scalene(sides):
    a, b, c = sides
    if a + b >= c and b + c >= a and a + c >= b in (a, b, c):
        if a != b and b != c and a != c:
            scalene = True
        else:
            scalene = False
    else:
        scalene = False
            
    return is_triangle(sides) and scalene
