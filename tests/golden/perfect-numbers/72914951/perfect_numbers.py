import math

def classify(number):
    if number <= 0:
        raise ValueError("Classification is only possible for positive integers.")
    if number == 1:
        return 'deficient'
    end = int(math.sqrt(number)) + 1
    divisors = [(i, number / i) for i in range(2, end) if number % i == 0]
    flattened_divisors = set([int(divisor) for d in divisors for divisor in d])
    aliquot_sum = sum(flattened_divisors) + 1
    if aliquot_sum == number:
        return 'perfect'
    elif number < aliquot_sum:
        return 'abundant'
    else:
        return 'deficient'
