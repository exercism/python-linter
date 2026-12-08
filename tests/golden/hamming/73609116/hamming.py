def distance(strand_a, strand_b):
    len_a, len_b = len(strand_a), len(strand_b)
    if len_a != len_b:
        raise ValueError("Strands must be of equal length.")
    count = 0
    for index, value in enumerate(strand_a):
            if value != strand_b[index]:
                    count += 1


    return count

