import re

def cipher_text(plain_text):
    text = re.sub(r"[^\w]", "", plain_text).lower()
    lenght = len(text)
    square = 2
    if lenght < square:
        return text
    while lenght > square ** 2:
        square += 1
    if square ** 2 >= lenght:
        if square * (square - 1) > lenght:
            c = square
            r = square - 1
        else:
            c = r = square
    text = text + " " * (r * c - lenght)
    mass = []
    for i in range(c):
        mass.append(text[i::c])
    return " ".join(mass)
        
