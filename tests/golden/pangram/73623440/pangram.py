def is_pangram(sentence):
    alphabets= "abcdefghijklmnopqrstuvwxyz"

    letters =[char.lower() for char in sentence if char.isalpha()]

    return set(alphabets) == set(letters)
    