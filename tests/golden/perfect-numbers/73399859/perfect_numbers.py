def classify(number):
    """ A perfect number equals the sum of its positive divisors.

    :param number: int a positive integer
    :return: str the classification of the input integer
    """
    if number > 0 and isinstance(number,int):
        total = sum([item for item in range(1,(number//2)+1) if number%item == 0])
        if total > number:
            return "abundant"
        if total == number:
            return "perfect"
        return "deficient"
    raise ValueError("Classification is only possible for positive integers.")