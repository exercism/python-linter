from string import ascii_lowercase, ascii_uppercase

ALPHABET_UPPER = [alpha for alpha in ascii_uppercase]
ALPHABET_LOWER = [alpha for alpha in ascii_lowercase]
ALPHABET_COUNT = len(ALPHABET_UPPER)

def rotate(text, key):
    message = ""

    for c in text:
        if not c.isalpha():
            message += c
            continue
        
        if c.isupper():
            idx = ALPHABET_UPPER.index(c)
            trimmed_c = ALPHABET_UPPER[(idx + key) % ALPHABET_COUNT]
        else:
            idx = ALPHABET_LOWER.index(c)
            trimmed_c = ALPHABET_LOWER[(idx + key) % ALPHABET_COUNT]
        message += trimmed_c
    return message
