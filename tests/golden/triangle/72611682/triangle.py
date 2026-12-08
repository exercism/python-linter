import itertools


def equilateral(sides):
    return is_triangle(sides) and sides[0] == sides[1] and sides[0] == sides[2]


def isosceles(sides):
    return is_triangle(sides) and (sides[0] == sides[1] or sides[0] == sides[2] or sides[1] == sides[2])


def scalene(sides):
    return is_triangle(sides) and not isosceles(sides)


def is_triangle(sides):
    return all([True if item > 0 else False for item in sides]) and all(
        [True if item[0] + item[1] > item[2] else False for item in itertools.permutations(sides, 3)])
