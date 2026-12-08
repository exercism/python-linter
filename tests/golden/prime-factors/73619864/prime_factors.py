def factors(value):
    result = []
    divisor = 2

    while value > 1:
        if value % divisor != 0:
            if divisor == 2: divisor += 1
            else: divisor += 2
            continue

        value //= divisor
        result.append(divisor)

    return result
