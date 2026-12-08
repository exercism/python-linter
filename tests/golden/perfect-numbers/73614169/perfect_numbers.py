def classify(number):
    """ A perfect number equals the sum of its positive divisors.

    :param number: int a positive integer
    :return: str the classification of the input integer
    """
    sum = 0
    for item in range(1,number):
        if number % item == 0:
            sum = item + sum
    if sum == number and number > 0:
        return "perfect"
    elif sum > number and number > 0:
        return "abundant"
    elif sum < number and number > 0:
        return "deficient"
    elif number < 1:
        raise ValueError("Classification is only possible for positive integers.")
            
            
