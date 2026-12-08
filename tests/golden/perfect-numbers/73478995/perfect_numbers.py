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
    aliquot_sum = sum(get_divisors(number))
    if number == aliquot_sum: return "perfect"
    elif number < aliquot_sum: return "abundant"
    else: return "deficient"

def get_divisors(number) -> list[int]:
    """Get the given number's divisors.

    Parameters:
        number (int): The number to be analyzed.
    Returns:
        list: List of the number's divisors, excluding itsel.

    Examples:
        >>> get_divisors(15)
        [1, 3, 5]
        >>> get_divisors(6)
        [1, 2, 3]
        >>> get_divisors(28)
        [1, 2, 4, 7, 14]
        >>> get_divisors(12)
        [1, 2, 3, 4, 6]
        >>> get_divisors(24)
        [1, 2, 3, 4, 6, 8, 12]
    """
    if number == 1: return []
    found_divisors: list[int] = [1]
    current_number = number
    for possible_div in range(2, number):
        if current_number < possible_div:
            break
        if current_number % possible_div == 0:
            found_divisors.append(possible_div)
    return found_divisors
