def solve(puzzle):
    from itertools import permutations
    import re
    puzzle = puzzle.replace("=", "==")
    letters = ''.join(set(filter(str.isalpha, puzzle)))
    perms = permutations("1234567890", len(letters))
    for p in perms:
        resp = dict(zip(letters, ''.join(p)))
        trans = str.maketrans(resp)
        eq = puzzle.translate(trans)
        if not re.search(r'\b0\d', eq) and eval(eq):
            return resp
