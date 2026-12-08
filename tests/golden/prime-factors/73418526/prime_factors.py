def factors(value):
    i = 2
    factorisation = []
    while i ** 2 <= value:
        if value % i:
            i += 1
        else:
            value //= i
            factorisation.append(i)
    None if value <= 1 else factorisation.append(value)
    return factorisation
