def is_pangram(sentence):
    alphabet = list("abcdefghijklmnopqrstuvwxyz")
    pangram_checker = list("abcdefghijklmnopqrstuvwxyz")
    for letter in sentence.lower():
        if letter in alphabet and letter in pangram_checker:
            pangram_checker.remove(letter)
    return pangram_checker == []
    
    