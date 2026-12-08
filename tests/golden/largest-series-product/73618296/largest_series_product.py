import math


def largest_product(series, size):
    if size < 0:
        raise ValueError("span must not be negative")
    if size > len(series):
        raise ValueError("span must not exceed string length")
    if not series.isdigit() and series != "":
        raise ValueError("digits input must only contain digits")

    if size == 0:
        return 1

    digits = [int(ch) for ch in series]
    max_prod = 0

    for start in range(len(digits) - size + 1):
        window = digits[start : start + size]
        product = math.prod(window)
        if product > max_prod:
            max_prod = product

    return max_prod