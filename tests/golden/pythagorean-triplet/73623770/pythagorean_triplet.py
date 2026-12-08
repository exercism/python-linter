def triplets_with_sum(number):
    triplets = []
    # From a + b + c = number and a^2 + b^2 = c^2, solving for b gives:
    #   b = number * (number - 2a) / (2 * (number - a))
    for a in range(1, number // 3 + 1):
        numerator = number * (number - 2 * a)
        denominator = 2 * (number - a)
        if denominator == 0 or numerator % denominator != 0:
            continue
        b = numerator // denominator
        c = number - a - b
        if a < b < c:
            triplets.append([a, b, c])
    return triplets
