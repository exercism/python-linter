def rectangles(strings):
    count = 0

    if not strings:
        return 0

    rows = len(strings)
    cols = len(strings[0])

    for r1 in range(rows):
        for r2 in range(r1 + 1, rows):
            for c1 in range(cols):
                for c2 in range(c1 + 1, cols):

                    if (strings[r1][c1] == '+' and
                        strings[r1][c2] == '+' and
                        strings[r2][c1] == '+' and
                        strings[r2][c2] == '+'):

                        valid = True

                        for c in range(c1 + 1, c2):
                            if strings[r1][c] not in '+-':
                                valid = False
                            if strings[r2][c] not in '+-':
                                valid = False

                        for r in range(r1 + 1, r2):
                            if strings[r][c1] not in '+|':
                                valid = False
                            if strings[r][c2] not in '+|':
                                valid = False

                        if valid:
                            count += 1

    return count