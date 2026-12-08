def sum_of_multiples(limit, multiples):
    result = set()
    for multiple in multiples:
        initial = multiple
        while True:
            if multiple >= limit or multiple == 0:
                break
            result.add(multiple)
            multiple += initial
    return sum(result)
            
