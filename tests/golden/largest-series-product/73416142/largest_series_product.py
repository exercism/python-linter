def largest_product(series, size):
    if size > len(series):
        raise ValueError("span must not exceed string length")
    elif size < 0:
        raise ValueError("span must not be negative")
    
    for n in series:
        if not n.isdigit():
            raise ValueError("digits input must only contain digits")

    max_p = 0
    for start in range(0, len(series) - size + 1):
        product = 1
        num = series[start : start + size]
        for i in num:
            product *= int(i)
        if product > max_p:
            max_p = product
    return max_p