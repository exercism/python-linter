def classify(number):
    """ A perfect number equals the sum of its positive divisors.

    :param number: int a positive integer
    :return: str the classification of the input integer
    """
    if number <= 0:
        raise ValueError("Classification is only possible for positive integers.")
    total_num = 0
    for i in range(1, number):
        if number%i == 0:
            total_num = total_num + i
        else:
            total_num = total_num
    if total_num == number:
        return  "perfect"
    elif total_num < number:
        return "deficient"
    elif total_num > number:
        return "abundant"
        
            
   
        
