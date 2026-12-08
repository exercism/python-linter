def prime(number):
    if number < 1:
        raise ValueError("there is no zeroth prime")
    primes = [2]
    candidate = 3
    while len(primes) < number:
        for known in primes:
            if known * known > candidate:
                primes.append(candidate)
                break
            if candidate % known == 0:
                break
        candidate += 2
    return primes[number - 1]
