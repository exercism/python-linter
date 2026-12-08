def solve(puzzle):
    from itertools import permutations
    import re
    return next(filter(lambda x: x[1], ((dict(zip(letters, map(int, p))), not re.search(r'\b0\d', eq) and eval(eq)) for letters in [''.join(set(filter(str.isalpha, puzzle)))] for p in permutations("1234567890", len(letters)) for eq in [puzzle.translate(str.maketrans(letters, ''.join(p)))])),(None,0))[0]
