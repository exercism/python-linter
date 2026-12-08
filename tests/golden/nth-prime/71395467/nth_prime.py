from itertools import count, takewhile, dropwhile
from math import isqrt


def prime(number):
    if number < 1:
        raise ValueError('there is no zeroth prime')
    for _, prm in dropwhile(lambda t: t[0] < number, enumerate(__prime_numbers(), 1)):
        return prm

def __prime_numbers():
    primes = [2]
    yield 2
    for maybe in count(3, 2):
        maybe_sqrt = isqrt(maybe)
        if all(maybe % prm != 0 for prm in takewhile(lambda p: p <= maybe_sqrt, primes)):
            primes.append(maybe)
            yield maybe
