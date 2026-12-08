
def annotate(minefield):
    if not minefield:
        return []

    width = len(minefield[0])

    # Validate the board
    for row in minefield:
        if len(row) != width:
            raise ValueError("The board is invalid with current input.")

        if any(char not in " *" for char in row):
            raise ValueError("The board is invalid with current input.")

    rows = len(minefield)
    result = []

    for r in range(rows):
        new_row = ""

        for c in range(width):
            if minefield[r][c] == "*":
                new_row += "*"
            else:
                count = 0

                for dr in (-1, 0, 1):
                    for dc in (-1, 0, 1):
                        nr = r + dr
                        nc = c + dc

                        if 0 <= nr < rows and 0 <= nc < width:
                            if minefield[nr][nc] == "*":
                                count += 1

                if count == 0:
                    new_row += " "
                else:
                    new_row += str(count)

        result.append(new_row)

    return result


# Exercism compatibility
def board(minefield):
    return annotate(minefield)
