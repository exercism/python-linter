def prime(number: int) -> int | ValueError:
    """returns the nth prime number"""
    if number < 1:
        raise ValueError("there is no zeroth prime")

    primes = [2,3]
    candidate = primes[-1] + 2
    while number > len(primes):
        for p in primes:
            if p*p > candidate:
                primes.append(candidate)
                break
            if candidate % p == 0:
                break
        candidate += 2
    return primes[number - 1]
