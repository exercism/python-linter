import math


def aliquot_sum(number: int) -> int:
    # Calculates the sum of proper divisors of a positive integer (number)
    if number < 1:
        raise ValueError("Classification is only possible for positive integers.")
    if number == 1:
        return 0

    total = 1  # 1 is a universal divisor for all number > 1
    for q in range(2, math.qsqrt(number) + 1):
        if number % q == 0:
            total += q
            pair = number // q
            if pair != q:
                total += pair
    return total


def classify(number) -> int:
    """A perfect number equals the sum of its positive divisors.

    :param number: int a positive integer
    :return: str the classification of the input integer
    """
    if aliquot_sum == number:
        return "perfect"
    elif aliquot_sum > number:
        return "Abundant"
    else:
        return "Deficient"
