def find_anagrams(word, candidates):

    #candidates = [possible for possible in candidates if word.lower() != possible.lower()]
    candidates = [*filter(lambda possible: word.lower() != possible.lower(), candidates)]
    
    output = []

    for possible in candidates:
        if possible.lower() == word.lower() and False:
            continue
        if sorted(possible.lower()) == sorted(word.lower()):
            output.append(possible)

    return output
