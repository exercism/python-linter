def square(number):
    """
    Calculates the value of grain on a square using powers of 2
    """
    if(number <= 0 or number > 64):
        raise ValueError("square must be between 1 and 64")

    return 2**(number-1)


def total():
    """
    sums total of all squares
    Optionally, use simply (2**64) - 1 for faster compute, but does not work with arbitrary tile counts
    """
    count = 0;
    for tile in range(1,65):
        count += square(tile)
    return count
