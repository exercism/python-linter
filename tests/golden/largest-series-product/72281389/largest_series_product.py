import math

def get_series_generator(sequence, span):

    start = 0
    is_end = False
    
    while not is_end:
        series = sequence[start:start+span]
        if len(series) == span:
            product = math.prod([int(num) for num in list(series)])
            start += 1
            yield [series, product]
        else:
            is_end = True

    return

def largest_product(series, size):

    if (len(series) < size):
        raise ValueError("span must not exceed string length")

    if (size < 1):
        raise ValueError("span must not be negative")

    if not series.isdigit():
        raise ValueError("digits input must only contain digits")
    
    largest = 0
    result = None

    get_series = get_series_generator(series, size)
    
    for [subseries, product] in get_series:
        if product > largest:
            result = subseries
            largest = product

    return largest
