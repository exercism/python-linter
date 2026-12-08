proteinDict = {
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
    "UAA": "STOP",
    "UAG": "STOP",
    "UGA": "STOP",
}


def proteins(strand):
    finalStrand = []
    checkWord = ""
    for i in range(0, len(strand), 3):
        checkWord = strand[i:i+3]
        if checkWord == "UAA" or checkWord == "UAG" or checkWord == "UGA":
            break
        elif checkWord in proteinDict:
            finalStrand.append(proteinDict[checkWord])

    return finalStrand