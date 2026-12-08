import re

def match_format(letters):
    return re.match(r"^[0-9]{9}[0-9X]$", letters)

def remove_dash(letters):
    return list(
        filter(
            lambda l: l != '-',
            letters,
        )
    )

def is_valid(isbn):
    letters = list(isbn)
    letters = remove_dash(letters)

    if not match_format(''.join(letters)): return False

    a, b, c, d, e, f, g, h, i, j = letters
    if j == 'X': j = 10

    return (int(a) * 10 + int(b) * 9 + int(c) * 8 + int(d) * 7 + int(e) * 6 + int(f) * 5 + int(g) * 4 + int(h) * 3 + int(i) * 2 + int(j) * 1) % 11 == 0
    
