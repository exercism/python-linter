def proteins(strand):
    codons = []
    proteins = []
    amino_acid = {
        "AUG": "Methionine",
        "UUU": "Phenylalanine",
        "UUC": "Phenylalanine",
        "UUA": "Leucine",
        "UUG": "Leucine",
        "UCU": "Serine",
        "UCC": "Serine",
        "UCA": "Serine",
        "UCG": "Serine",
        "UAC": "Tyrosine",
        "UAU": "Tyrosine",
        "UGG": "Tryptophan",
        "UGU": "Cysteine",
        "UGC": "Cysteine"
    }
    if len(strand) == 3:
        if strand in ("UAA","UAG", "UGA"):
            return []
        return [amino_acid[strand]]
    for i in range(0,len(strand) - 2, 3):
        codon = strand[i: i + 3]
        if codon in ("UAA","UAG", "UGA"):
            break
        else:
            codons.append(codon)
    for codon in codons:
        proteins.append(amino_acid[codon])

    return proteins
        
