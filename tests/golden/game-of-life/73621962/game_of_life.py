
def tick(matrix):
    if not matrix:
        return []

    rows = len(matrix)
    cols = len(matrix[0])

    new_matrix = []

    for r in range(rows):
        new_row = []

        for c in range(cols):
            live_neighbors = 0

            # Check all 8 neighboring cells
            for dr in [-1, 0, 1]:
                for dc in [-1, 0, 1]:

                    # Skip the current cell
                    if dr == 0 and dc == 0:
                        continue

                    nr = r + dr
                    nc = c + dc

                    # Check boundaries
                    if 0 <= nr < rows and 0 <= nc < cols:
                        if matrix[nr][nc] == 1:
                            live_neighbors += 1

            # Apply Game of Life rules
            if matrix[r][c] == 1:
                if live_neighbors in [2, 3]:
                    new_row.append(1)
                else:
                    new_row.append(0)

            else:
                if live_neighbors == 3:
                    new_row.append(1)
                else:
                    new_row.append(0)

        new_matrix.append(new_row)

    return new_matrix
