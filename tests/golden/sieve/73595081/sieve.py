def primes(limit):
    if limit <= 1:
        return []
    numbers = list(range(limit +1))
    numbers.remove(0)
    numbers.remove(1)
    index = 0
    while index != len(numbers):
        prime = numbers[index]
        multiples = range(prime *2, limit +1, prime)
        for multiple in multiples:
            try:
                numbers.remove(multiple)
            except:
                continue
        index += 1
    return numbers
        