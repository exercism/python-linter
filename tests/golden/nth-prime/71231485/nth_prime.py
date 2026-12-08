def prime(number):
    if number <= 0:
        raise ValueError('there is no zeroth prime')
    primes = [2]
    current_number = 3
    while len(primes) < number:
        is_prime = True
        for current_prime in primes:
            if current_prime * current_prime > current_number:
                primes.append(current_number)
                break
            if current_number % current_prime == 0:
                break
        current_number += 2
    return primes[-1]