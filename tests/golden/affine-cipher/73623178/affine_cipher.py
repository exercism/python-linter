from math import gcd


def encode(plain_text, a, b):
    if gcd(a, 26) != 1:
        raise ValueError("a and m must be coprime.")

    alphabet = "abcdefghijklmnopqrstuvwxyz"
    result = ""

    plain_text = plain_text.lower()

    for char in plain_text:
        if char.isascii() and char.isalpha():
            x = alphabet.index(char)
            encrypted = (a * x + b) % 26
            result += alphabet[encrypted]

        elif char.isascii() and char.isdigit():
            result += char

    return " ".join(
        result[i:i + 5]
        for i in range(0, len(result), 5)
    )


def decode(ciphered_text, a, b):
    if gcd(a, 26) != 1:
        raise ValueError("a and m must be coprime.")

    alphabet = "abcdefghijklmnopqrstuvwxyz"
    result = ""

    inverse = pow(a, -1, 26)

    ciphered_text = ciphered_text.lower()

    for char in ciphered_text:
        if char.isascii() and char.isalpha():
            y = alphabet.index(char)
            decrypted = (inverse * (y - b)) % 26
            result += alphabet[decrypted]

        elif char.isascii() and char.isdigit():
            result += char

    return result