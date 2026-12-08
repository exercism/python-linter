def square(number):
    
    if number > 64 or number < 1:
        raise ValueError("square must be between 1 and 64")
    elif type(number) != int:
        raise ValueError("square must be an integer")
    
    return 2 ** (number - 1)


def total():
    return sum([square(n) for n in range(1, 65)])
    