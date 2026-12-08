def is_pangram(sentence):
    sentence = sentence.lower()

    letters = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]
    
    for letter in sentence:
        if letter in letters:
            letters.remove(letter)

    return letters == []
