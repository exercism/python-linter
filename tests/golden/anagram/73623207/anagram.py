def find_anagrams(word, candidates):
    #generalize the case
    #compare if the two strings are exact the same
    #compare if the two strings have the exact same list of letters, this can be done by comparing the list of letters.
    word_lower = word.lower()
    base_list =sorted([letter for letter in word_lower])
    
    anagram = []

    for candidate in candidates:
        candidate_lower = candidate.lower()
        
        if candidate_lower == word_lower:
            continue

        candidate_list = sorted([letter for letter in candidate_lower])

        if base_list == candidate_list:
            anagram.append(candidate)

    return anagram
            
        
        
