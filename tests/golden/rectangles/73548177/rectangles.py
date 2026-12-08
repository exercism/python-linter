
def rectangles(strings):
    if not strings:
        return 0

    rows = len(strings)
    cols = len(strings[0])
    count = 0

    for top in range(rows):
        for bottom in range(top + 1, rows):

            for left in range(cols):
                if strings[top][left] not in '+|':
                    continue

                if strings[bottom][left] not in '+|':
                    continue

                for right in range(left + 1, cols):

                    if strings[top][right] not in '+-':
                        continue

                    if strings[bottom][right] not in '+-':
                        continue

                    valid = True

                    # Check top and bottom horizontal edges
                    for col in range(left, right + 1):
                        if strings[top][col] not in '+-':
                            valid = False
                            break

                        if strings[bottom][col] not in '+-':
                            valid = False
                            break

                    if not valid:
                        continue

                    # Check left and right vertical edges
                    for row in range(top, bottom + 1):
                        if strings[row][left] not in '+|':
                            valid = False
                            break

                        if strings[row][right] not in '+|':
                            valid = False
                            break

                    if valid:
                        count += 1

    return count
