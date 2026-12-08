import math

def classify(n):
    if n < 1:
        raise ValueError("Classification is only possible for positive integers.")
    divisors = []
    for i in range(1, int(math.isqrt(n))+1):
        if n % i == 0:
            divisors.append(i)
            if i != n//i:
                divisors.append(n//i)
    sorted_list = divisors.sort()
    sorted_list = divisors[:-1]
    summ = sum(sorted_list)
    if summ == n:
        return "perfect"
    elif summ > n:
        return "abundant"
    return "deficient"