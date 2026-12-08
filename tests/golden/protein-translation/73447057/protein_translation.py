def proteins(strand):
    # Build a dictionary with the keys as the codons and values as the acid names.
    codon_to_amino = {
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

    # This to store the completed amino acids.
    amino_list = []
    # This to store the sliced 3-piece nucleotides.
    sliced_list = []
    # Variable I'm going to use to add nucleotides to as I loop through the input.
    current_codon = ""

    # Loop through the nucleotides within the input strand.
    for nucleotide in strand:
        # Add the nucleotide to current_codon.
        current_codon += nucleotide
        # If there are 3 characters already in current_codon...
        if len(current_codon) == 3:
            # ...add it to the sliced_list.
            sliced_list.append(current_codon)
            # Reset current_codon to blank.
            current_codon = ""
    # Loop through the new sliced_list and return the amino acid name then store it in the amino_list.
    for codon in sliced_list:
        # If it's one of the STOP codons...
        if codon_to_amino.get(codon) == "STOP":
            # ... exit and return the current amino_list.
            break
        # For any of the others, pull the relevent amino acid name from the dictionary and add it to the amino_list.
        else:
            # Unless there are trailing codons then raise a ValueError.
            if current_codon != "":
                raise ValueError("Trailing codons not following a STOP.")
            else:
                amino_list.append(codon_to_amino.get(codon))
    return amino_list