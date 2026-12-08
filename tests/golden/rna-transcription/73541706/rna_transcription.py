def to_rna(dna_strand):
    complements = {"G": "C", "C": "G", "T": "A", "A": "U"}

    try:
        return "".join(complements[nucleotide] for nucleotide in dna_strand)
    except KeyError:
        raise ValueError("Invalid nucleotide.")