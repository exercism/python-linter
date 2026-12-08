
from math import gcd


def encode(plain_text, a, b):
    m = 26

    if gcd(a, m) != 1:
        raise ValueError("a and m must be coprime.")

    encrypted = []

    for char in plain_text.lower():
        if char.isalpha():
            x = ord(char) - ord('a')
            y = (a * x + b) % m
            encrypted.append(chr(y + ord('a')))

        elif char.isdigit():
            encrypted.append(char)

    # Group ciphertext into blocks of five characters.
    result = ''.join(encrypted)
    return ' '.join(
        result[i:i + 5]
        for i in range(0, len(result), 5)
    )


def decode(ciphered_text, a, b):
    m = 26

    if gcd(a, m) != 1:
        raise ValueError("a and m must be coprime.")

    # Find modular multiplicative inverse of a.
    a_inverse = pow(a, -1, m)

    decrypted = []

    for char in ciphered_text.lower():
        if char.isalpha():
            y = ord(char) - ord('a')
            x = (a_inverse * (y - b)) % m
            decrypted.append(chr(x + ord('a')))

        elif char.isdigit():
            decrypted.append(char)

    return ''.join(decrypted)
