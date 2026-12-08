def classify(number):
    """ A perfect number equals the sum of its positive divisors.
    :param number: int a positive integer
    :return: str the classification of the input integer
    """
    if number < 1:
        # if a number to be classified is less than 1.
        raise ValueError("Classification is only possible for positive integers.")
    sum_divisors = sum(numb for numb in range(1, number // 2 + 1) if number % numb == 0)
    if sum_divisors > number: return "abundant"
    elif sum_divisors < number: return "deficient"
    return "perfect"

        

        
    