
import math
import string

def encode(plain_text, a, b):
    if math.gcd(a, 26) != 1:
        raise ValueError("a and m must be coprime.")

    result = ""

    for char in plain_text.lower():
        if char.isalpha():
            x = ord(char) - ord('a')
            encrypted = (a * x + b) % 26
            result += chr(encrypted + ord('a'))

        elif char.isdigit():
            result += char

    # Divide ciphertext into groups of 5
    groups = [result[i:i+5] for i in range(0, len(result), 5)]

    return " ".join(groups)


def decode(ciphered_text, a, b):
    if math.gcd(a, 26) != 1:
        raise ValueError("a and m must be coprime.")

    result = ""

    # Find modular multiplicative inverse
    a_inverse = pow(a, -1, 26)

    for char in ciphered_text.lower():
        if char.isalpha():
            y = ord(char) - ord('a')
            decrypted = (a_inverse * (y - b)) % 26
            result += chr(decrypted + ord('a'))

        elif char.isdigit():
            result += char

    return result
