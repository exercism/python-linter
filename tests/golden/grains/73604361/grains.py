def square(number):
    # Each timestep doubles the previous steps output
    if number < 1:
        raise ValueError("square must be between 1 and 64")
    elif number > 64:
        raise ValueError("square must be between 1 and 64")
    return 1 * pow(2, number-1)


def total():
    total = 0
    for i in range(1, 65):
        total += square(i)
    return total
