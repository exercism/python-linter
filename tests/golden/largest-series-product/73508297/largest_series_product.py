def largest_product(series, size):
    # Check for negative span
    if size < 0:
        raise ValueError("span must not be negative")

    # Check if span is greater than the series length
    if size > len(series):
        raise ValueError("span must not exceed string length")

    # Check whether all characters are digits
    if not series.isdigit():
        raise ValueError("digits input must only contain digits")

    # Product of zero numbers is 1
    if size == 0:
        return 1

    largest = 0

    # Check every possible group of consecutive digits
    for i in range(len(series) - size + 1):
        product = 1

        for digit in series[i:i + size]:
            product *= int(digit)

        if product > largest:
            largest = product

    return largest
    