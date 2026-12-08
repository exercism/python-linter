def square(number):
    try:
        if not 1 <= number <= 64:
            raise ValueError("square must be between 1 and 64")     
        return 2 ** (number - 1)
    except ValueError:
        raise


def total():
    total = 0
    grid = 64
    while grid > 0:
        total += square(grid)
        grid -= 1
    return total
        
