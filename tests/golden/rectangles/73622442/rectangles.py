
def rectangles(corners):
    if not corners:
        return 0

    rows = len(corners)
    cols = len(corners[0])
    total = 0

    for top in range(rows):
        for left in range(cols):

            if corners[top][left] != "+":
                continue

            for right in range(left + 1, cols):

                if corners[top][right] != "+":
                    continue

                if not all(corners[top][c] in "+-"
                           for c in range(left, right + 1)):
                    continue

                for bottom in range(top + 1, rows):

                    if corners[bottom][left] != "+":
                        continue

                    if corners[bottom][right] != "+":
                        continue

                    if not all(corners[bottom][c] in "+-"
                               for c in range(left, right + 1)):
                        continue

                    valid = True

                    for r in range(top, bottom + 1):
                        if corners[r][left] not in "+|":
                            valid = False
                            break

                        if corners[r][right] not in "+|":
                            valid = False
                            break

                    if valid:
                        total += 1

    return total
