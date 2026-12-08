
def annotate(garden):
    if not garden:
        return []

    rows = len(garden)
    cols = len(garden[0])

    # Check whether the board is valid
    for row in garden:
        if len(row) != cols:
            raise ValueError("The board is invalid with current input.")

        for ch in row:
            if ch != ' ' and ch != '*':
                raise ValueError("The board is invalid with current input.")

    result = []

    for r in range(rows):
        new_row = ""

        for c in range(cols):
            if garden[r][c] == '*':
                new_row += '*'
            else:
                count = 0

                # Check all 8 neighboring positions
                for dr in [-1, 0, 1]:
                    for dc in [-1, 0, 1]:
                        nr = r + dr
                        nc = c + dc

                        if 0 <= nr < rows and 0 <= nc < cols:
                            if garden[nr][nc] == '*':
                                count += 1

                if count == 0:
                    new_row += ' '
                else:
                    new_row += str(count)

        result.append(new_row)

    return result
