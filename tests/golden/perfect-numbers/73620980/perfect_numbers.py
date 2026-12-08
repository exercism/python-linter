def classify(number):
    """ A perfect number equals the sum of its positive divisors.

    :param number: int a positive integer
    :return: str the classification of the input integer
    """
    base_number = int(number)

    #Check if the number is greater than one. If yes, continue. 
    if base_number < 1:
        raise ValueError("Classification is only possible for positive integers.")
    
    else:
        proper_divisers = []

        #find all proper divisers and append them to the list
        for number in range(1, base_number - 1):
            if base_number % number == 0:
                proper_divisers.append(number)
            else:
                continue

        #add all the proper_divisers together
        total = sum(proper_divisers)

        
    #Define the number as perfect, abundant, or deficient
    if base_number == total:
        verdict = "perfect"
    elif base_number < total:
        verdict = "abundant"
    else:
        verdict = "deficient"

    return verdict
    
    