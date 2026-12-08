def distance(strand_a, strand_b):
    """Define the Hamming distance between two DNA strands."""

    if len(strand_a) != len(strand_b):
        raise ValueError('Strands must be of equal length.')
        
    else:
        dist = 0
        for base in range(len(strand_a)):
            
            if strand_a[base] != strand_b[base]:
                dist += 1
            else:
                continue

    return dist
