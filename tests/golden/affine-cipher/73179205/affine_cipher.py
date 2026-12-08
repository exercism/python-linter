def encode(plain_text, a, b):
    pass


def decode(ciphered_text, a, b):
    pass


from math import gcd

ALPHABET_SIZE = 26


def _mmi(a, m=ALPHABET_SIZE):
    """Modular multiplicative inverse of a mod m (a and m must be coprime)."""
    for x in range(1, m):
        if (a * x) % m == 1:
            return x


def _check_key(a):
    if gcd(a, ALPHABET_SIZE) != 1:
        raise ValueError("a and m must be coprime.")


def _shift(text, transform):
    """Apply transform to each letter, drop spaces and punctuation, keep digits."""
    result = []
    for char in text.lower():
        if char.isascii() and char.isalpha():
            index = ord(char) - ord("a")
            result.append(chr(transform(index) % ALPHABET_SIZE + ord("a")))
        elif char.isascii() and char.isdigit():
            result.append(char)
    return "".join(result)


def encode(plain_text, a, b):
    _check_key(a)
    cipher = _shift(plain_text, lambda i: a * i + b)
    # Groups of five letters separated by spaces
    return " ".join(cipher[i:i + 5] for i in range(0, len(cipher), 5))


def decode(ciphered_text, a, b):
    _check_key(a)
    inverse = _mmi(a)
    return _shift(ciphered_text, lambda y: inverse * (y - b))