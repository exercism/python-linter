from itertools import count, takewhile

def prime(number):
    if number < 1:
        raise ValueError("there is no zeroth prime")
    primes = []
    for candidate in count(2):
        if all(candidate % p for p in takewhile(lambda p: p * p <= candidate, primes)):
            primes.append(candidate)
            if len(primes) == number:
                return candidate