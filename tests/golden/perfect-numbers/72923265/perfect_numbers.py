import math

def classify(number):
    if number <= 0:
        raise ValueError("Classification is only possible for positive integers.")
    if number == 1:
        return 'deficient'
    end = int(math.sqrt(number)) + 1
    divisors = set([divisor for d in range(2, end) for divisor in (d, int(number / d)) if number % d == 0])
    aliquot_sum = sum(divisors) + 1
    if aliquot_sum == number:
        return 'perfect'
    elif number < aliquot_sum:
        return 'abundant'
    else:
        return 'deficient'