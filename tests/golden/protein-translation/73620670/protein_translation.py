def proteins(strand):
    result = []
    codons = {
        "AUG" : "Methionine",
        "UUU" : "Phenylalanine",
        "UUC" : "Phenylalanine",
        "UUA" : "Leucine",
        "UUG" : "Leucine",
        "UCU" : "Serine",
        "UCC" : "Serine",
        "UCA" : "Serine",
        "UCG" : "Serine",
        "UAU" : "Tyrosine",
        "UAC" : "Tyrosine",
        "UGU" : "Cysteine",
        "UGC" : "Cysteine",
        "UGG" : "Tryptophan",
        "UAA" : "STOP",
        "UAG" : "STOP",
        "UGA" : "STOP",
    }
    string = ""
    strings = []
    counter = 0
    for i in strand:
        string = string + i
        counter += 1
        if counter == 3:
            strings.append(string)
            string = ""
            counter = 0
    for i in strings:
        if codons[i] == "STOP":
            break
        else:
            result.append(codons[i])
    return result
            
