def distance(strand_a, strand_b):
    if len(strand_a) != len(strand_b):
        raise ValueError("Strands must be of equal length.") 
    return len([strand for i, strand in enumerate(strand_a) if strand_a[i] != strand_b[i]])