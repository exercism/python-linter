def equilateral(sides):
    is_equilateral = sides[0] == sides[1] == sides[2]
    return validation(sides) and is_equilateral

def isosceles(sides):
    is_isosceles = sides[0] == sides[1] or sides[1] == sides[2] or sides[0] == sides[2]
    return validation(sides) and is_isosceles


def scalene(sides):
    is_scalene = not equilateral(sides) and not isosceles(sides)
    return validation(sides) and is_scalene

def validation(sides):
    if sum(sides) <= 0 or type(sides) == float:
        return False
    
    validation_a = sides[0] + sides[1] >= sides[2]   
    validation_b = sides[1] + sides[2] >= sides[0]    
    validation_c = sides[0] + sides[2] >= sides[1]

    return validation_a and validation_b and validation_c