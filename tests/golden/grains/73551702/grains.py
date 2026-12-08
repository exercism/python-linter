def square(number):
    # when the square value is not in the acceptable range        
    if 1 > number or number > 64:
        raise ValueError("square must be between 1 and 64")
    return 2 ** (number-1)


def total():
    grains = 0
    for number in range(1,65):
        grains += square(number)
    return grains
