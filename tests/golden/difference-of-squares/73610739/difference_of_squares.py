"""Difference of Squares"""

def square_of_sum(number):
    """Returns  the square of the sum of the first N natural numbers.
    Parameters:
        number (int): the limit
    Returns:
        int: the square of the sum of the numbers
    """
    return sum([num for num in range(1,number+1)])**2


def sum_of_squares(number):
    """Returns  the square of the sum of the first N natural numbers.
    Parameters:
        number (int): the limit
    Returns:
        int: the square of the sum of the numbers
    """
    return sum([num**2 for num in range(1,number+1)])


def difference_of_squares(number):
    """Returns the difference between the square of the sum and 
    the sum of the squares of the first N natural numbers.
    Parameters:
        number (int): the limit
    Returns:
        int: the difference
    """
    return square_of_sum(number) - sum_of_squares(number)
