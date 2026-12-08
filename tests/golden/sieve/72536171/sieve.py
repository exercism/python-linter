def primes(limit):
    if limit <= 1:
        return []
    num_range = [i for i in range(2, limit + 1)]
    num_marking = dict.fromkeys(num_range, "unmarked")
    for num in num_marking:
        if num_marking[num] == "unmarked":
            for i in range(num+num, limit + 1, num):
                num_marking[i] = "marked"
    return [num for num, marking in num_marking.items() if marking == "unmarked"]
