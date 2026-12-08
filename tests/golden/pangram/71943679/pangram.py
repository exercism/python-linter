def is_pangram(sentence):
    return set([chr(ord('a') + i) 
        for i 
        in range(0,26)]).issubset(set(sentence.lower()))