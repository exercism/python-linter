def to_rna(dna_strand):
    rna_strand = []
    for nucleotide in dna_strand:
        if nucleotide == "G":
            rna = "C"
        elif nucleotide == "C":
            rna = "G"
        elif nucleotide == "T":
            rna = "A"
        elif nucleotide == "A":
            rna = "U"
        rna_strand.append(rna)

    return "".join(rna_strand)
        
