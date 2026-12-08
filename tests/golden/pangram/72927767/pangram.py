def is_pangram(sentence):
    alphabet = {'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u',
              'v', 'w', 'x', 'y', 'z'}
    listed_sentence = (set([letter.lower() for letter in sentence.replace(" ", "") if letter.isalpha()]))
    return listed_sentence == alphabet
