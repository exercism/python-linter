def proteins(strand):
    proteins = {"Methionine": ["AUG"], 
                "Phenylalanine": ["UUU", "UUC"], 
                "Leucine": ["UUA", "UUG"], 
                "Serine": ["UCU", "UCC", "UCA", "UCG"], 
                "Tyrosine": ["UAU", "UAC"], 
                "Cysteine": ["UGU", "UGC"], 
                "Tryptophan": ["UGG"], 
                "stop" : ["UAA", "UAG", "UGA"] }
    result = []
    strand = strand
    chunks = [strand[i:i+3] for i in range (0, len(strand) ,3)]
    print(chunks)
    for rna in chunks:
        if rna in proteins["stop"]:
            break
        for key, value in proteins.items():
            if rna in value:
                result.append(key)
    return  result