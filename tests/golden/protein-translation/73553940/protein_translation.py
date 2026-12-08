codon_map = {
    "AUG": "Methionine",
    "UUU": "Phenylalanine",
    "UUC": "Phenylalanine",
    "UUA": "Leucine",
    "UUG": "Leucine",
    "UCU": "Serine",
    "UCC": "Serine",
    "UCA": "Serine",
    "UCG": "Serine",
    "UAU": "Tyrosine",
    "UAC": "Tyrosine",
    "UGU": "Cysteine",
    "UGC": "Cysteine",
    "UGG": "Tryptophan",
}

def proteins(strand):
    chunks = _chunk(strand).split()

    res = []
    for chunk in chunks:
        if chunk not in codon_map.keys():
            return res
        res.append(codon_map[chunk])
    return res

def _chunk(strand):
    if len(strand) <= 3:
        return strand
    return strand[:3] + " " + _chunk(strand[3:])