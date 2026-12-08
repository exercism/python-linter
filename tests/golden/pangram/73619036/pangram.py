ALPHABET = "abcdefghijklmnopqrstuvwxyz"


def is_pangram(sentence: str):
    available_letters = ALPHABET

    for caracter in sentence:
        if caracter.lower() in  available_letters:
             available_letters =  available_letters.replace(caracter.lower(), "")

    return True if  available_letters == "" else False
