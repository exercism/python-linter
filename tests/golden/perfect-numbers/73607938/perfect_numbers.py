def classify(number):
    if number < 1:
        raise ValueError("Classification is only possible for positive integers.")


    """ A perfect number equals the sum of its positive divisors.

    :param number: int a positive integer
    :return: str the classification of the input integer
    """
    if is_perfect(number):
        return 'perfect'
    elif is_abundant(number):
        return 'abundant'
    else:
        return 'deficient'

def factors(number):
    nbs = []
    for n in range(1, number):
        if (number % n == 0):
            nbs.append(n)
    return nbs

def sum_factors(factors):
    sum = 0
    for f in factors:
        sum += f
    return sum

def is_perfect(number):
    return sum_factors(factors(number)) == number

def is_abundant(number):
    return sum_factors(factors(number)) > number

def is_deficient(number):
    return sum_factors(factors(number)) < number

