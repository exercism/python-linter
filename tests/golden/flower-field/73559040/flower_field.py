
def annotate(minefield):
    if not minefield:
        return []

    rows = len(minefield)
    cols = len(minefield[0])

    for row in minefield:
        if len(row) != cols:
            raise ValueError("The board is invalid with current input.")

        for cell in row:
            if cell not in (" ", "*"):
                raise ValueError("The board is invalid with current input.")

    result = []

    for r in range(rows):
        new_row = ""

        for c in range(cols):
            if minefield[r][c] == "*":
                new_row += "*"
                continue

            count = 0

            for dr in (-1, 0, 1):
                for dc in (-1, 0, 1):
                    if dr == 0 and dc == 0:
                        continue

                    nr = r + dr
                    nc = c + dc

                    if 0 <= nr < rows and 0 <= nc < cols:
                        if minefield[nr][nc] == "*":
                            count += 1

            new_row += str(count) if count > 0 else " "

        result.append(new_row)

    return result
