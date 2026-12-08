
def largest_product(digits, span):
    if span < 0:
        raise ValueError("span must not be negative")

    if span > len(digits):
        raise ValueError("span must not exceed string length")

    if not digits.isdigit() and digits != "":
        raise ValueError("digits input must only contain digits")

    if span == 0:
        return 1

    largest = 0

    for i in range(len(digits) - span + 1):
        product = 1

        for j in range(i, i + span):
            product *= int(digits[j])

        if product > largest:
            largest = product

    return largest
