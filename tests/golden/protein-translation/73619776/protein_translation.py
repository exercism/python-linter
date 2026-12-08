AMINO_ACIDS = [
    "Methionine",
    "Phenylalanine",
    "Leucine",
    "Serine",
    "Tyrosine",
    "Cysteine",
    "Tryptophan"
]
CODON_MAP = {
    "AUG":0,
    
    "UUU":1,
    "UUC":1,
    
    "UUA":2,
    "UUG":2,
    
    "UCU":3,
    "UCC":3,
    "UCA":3,
    "UCG":3,

    "UAU":4,
    "UAC":4,

    "UGU":5,
    "UGC":5,

    "UGG":6,

    "UAA":None,
    "UAG":None,
    "UGA":None
}

def proteins(strand):
    result = []
    for left in range(0,len(strand),3):
        if CODON_MAP[strand[left:left+3]] == None:
            return result
        result.append(AMINO_ACIDS[CODON_MAP[strand[left:left+3]]])
    return result
