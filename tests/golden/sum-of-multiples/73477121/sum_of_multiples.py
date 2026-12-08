def sum_of_multiples(limit, multiples):
    
    factor = set()

    for number in multiples:
        if number == 0:
            continue
        else:
            for multiples in range(number, limit, number):
                factor.add(multiples)
        
    return sum(factor)
