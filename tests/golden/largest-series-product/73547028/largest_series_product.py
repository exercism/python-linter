from functools import reduce


def largest_product(s, n):
    if n < 0:
        raise ValueError('span must not be negative')
    elif n > len(s):
        raise ValueError('span must not exceed string length')
    if s == '' or n == 0:
        return 1

    def parse_int(s):
        try:
            return int(s)
        except:
            raise ValueError("digits input must only contain digits")
            
    def product(slice):
        return reduce(lambda x, y: x * y, map(parse_int, slice))
    return sorted([product(s[i:i + n]) for i in range(0, len(s) - n + 1)])[-1]