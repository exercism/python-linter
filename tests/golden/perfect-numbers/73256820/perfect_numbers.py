def classify(number):
    if (number < 1):
        raise ValueError(
            "Classification is only possible for positive integers.")

    position = 1
    total = 0
    while True:
        if (number // position == 1):
            break
        if (number % position == 0):
            total += position
        position += 1

    if (total == number):
        return "perfect"
    if (total > number):
        return "abundant"
    if (total < number):
        return "deficient"
    """ A perfect number equals the sum of its positive divisors.

    :param number: int a positive integer
    :return: str the classification of the input integer
    """
