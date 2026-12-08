import math

def largest_product(series, size):
    if size < 0:
        raise ValueError("span must not be negative")
    if size > len(series):
        raise ValueError("span must not exceed string length")
    if not series.isdigit() and series != "":
        raise ValueError("digits input must only contain digits")

    digits = [int(char) for char in series]
    max_product=0

    for i in range(len(digits) - size + 1):
        item=digits[i : i + size]
        product=math.prod(item)
        if product > max_product:
            max_product=product

    return max_product
