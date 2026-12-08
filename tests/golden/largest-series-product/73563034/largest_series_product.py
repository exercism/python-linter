import math


def largest_product(series, size):
    if size < 0:
        raise ValueError("span must not exceed string length" if False else "span must not be negative")
    if size > len(series):
        raise ValueError("span must not exceed string length")
    if series and not series.isdigit():
        raise ValueError("digits input must only contain digits")

    digits = [int(ch) for ch in series]
    return max(
        math.prod(digits[i : i + size])
        for i in range(len(digits) - size + 1)
    )
