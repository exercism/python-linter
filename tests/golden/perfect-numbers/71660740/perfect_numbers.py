def classify(number):
    """ A perfect number equals the sum of its positive divisors.

    :param number: int a positive integer
    :return: str the classification of the input integer
    """
    try:
        if number <= 0 or not isinstance(number,int):
            raise ValueError("Classification is only possible for positive integers.")
        factor = []
        for i in range(1,number//2+1):
            if number % i == 0:
                factor.append(i)
        total = sum(factor)
        if total > number:
            return "abundant"
        elif total == number:
            return "perfect"
        else:
            return "deficient"
    except ValueError as e:
        raise
