
def annotate(garden):
    if not isinstance(garden, list):
        raise ValueError("The board is invalid with current input.")

    if not garden:
        return []

    if not all(isinstance(row, str) for row in garden):
        raise ValueError("The board is invalid with current input.")

    width = len(garden[0])

    # Check that the board is rectangular
    if any(len(row) != width for row in garden):
        raise ValueError("The board is invalid with current input.")

    # Check valid characters
    if any(char not in " *" for row in garden for char in row):
        raise ValueError("The board is invalid with current input.")

    result = []

    for r in range(len(garden)):
        new_row = ""

        for c in range(width):
            if garden[r][c] == '*':
                new_row += '*'
                continue

            count = 0

            # Check all 8 neighbouring positions
            for dr in (-1, 0, 1):
                for dc in (-1, 0, 1):

                    if dr == 0 and dc == 0:
                        continue

                    nr = r + dr
                    nc = c + dc

                    if (0 <= nr < len(garden)
                            and 0 <= nc < width
                            and garden[nr][nc] == '*'):
                        count += 1

            if count == 0:
                new_row += ' '
            else:
                new_row += str(count)

        result.append(new_row)

    return result
