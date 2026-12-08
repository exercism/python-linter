def primes(limit):
    numbers = dict.fromkeys(range(2, limit+1), True)
    for num in numbers:
        if numbers[num]:
            for i in range(num*2, limit+1, num):
                numbers[i] = False
    return [num for num in numbers if numbers[num]]