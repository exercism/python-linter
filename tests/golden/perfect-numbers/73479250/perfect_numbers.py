def classify(number):
    """ A perfect number equals the sum of its positive divisors.

    Parameters:
        number (int): a positive integer
    Returns:
        str: the classification of the input integer

    Examples:
        >>> classify(6)
        'perfect'
        >>> classify(28)
        'perfect'
        >>> classify(12)
        'abundant'
        >>> classify(24)
        'abundant'
        >>> classify(8)
        'deficient'
    """
    if number <= 0:
        raise ValueError("Classification is only possible for positive integers.")
    aliquot_sum = sum([num for num in range(1, number) if number % num == 0])
    if number == aliquot_sum:
        return "perfect"
    if number < aliquot_sum:
        return "abundant"
    return "deficient"