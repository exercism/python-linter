RNA_dict = {"Methionine": ["AUG"], "Phenylalanine":["UUU", "UUC"], "Leucine":["UUA", "UUG"], 
           "Serine":["UCU", "UCC", "UCA", "UCG"], "Tyrosine":["UAU", "UAC"], "Cysteine":["UGU", "UGC"], "Tryptophan":["UGG"], "STOP":["UAA", "UAG", "UGA"]}

def proteins(strand):

    Amino_Acids = []
    for i in range(0,len(strand),3):
        sub_strand = strand[i:i+3]
        for key, value in RNA_dict.items():
            if sub_strand in value:
                acid = key
                break
        if acid == "STOP": return Amino_Acids
        Amino_Acids.append(key)
    return Amino_Acids