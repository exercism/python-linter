
def largest_product(series, size):
    if size < 0:
        raise ValueError("span must not be negative")

    if not series.isdigit() and series != "":
        raise ValueError("digits input must only contain digits")

    if size > len(series):
        raise ValueError("span must not exceed string length")

    if size == 0:
        return 1

    products = []

    for i in range(len(series) - size + 1):
        product = 1

        for digit in series[i:i + size]:
            product *= int(digit)

        products.append(product)

    return max(products)
