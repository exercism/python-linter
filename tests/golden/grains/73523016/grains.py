def square(number):
    try:
        if 64 >= number > 0:
            return 2 ** (number - 1)
        raise ValueError("square must be between 1 and 64")
    except ValueError:
        raise

def total():
    grains_total = 0
    for number in range(64):
        grains_total += square(number + 1)

    return grains_total
