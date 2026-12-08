def primes(limit):
    if limit < 2:
        return []

    result = []

    for i in range(2, limit + 1):
        result.append(i)

    for i in result:
        for j in range(i * 2, limit + 1, i):
            if j in result:
                result.remove(j)

    return result