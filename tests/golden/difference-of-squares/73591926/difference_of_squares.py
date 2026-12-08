"""difference of sum of squares and square of sums"""
def square_of_sum(number):
    """square of sum"""
    return sum(range(1, number + 1)) ** 2


def sum_of_squares(number):
    """sum of squares"""
    return sum([num * num for num in range(1, number + 1)])


def difference_of_squares(number):
    """difference"""
    return abs(sum_of_squares(number) - square_of_sum(number))
