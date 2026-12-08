
def tick(matrix):
    rows = len(matrix)
    
    if rows == 0:
        return []
    
    cols = len(matrix[0])
    result = []

    for i in range(rows):
        new_row = []

        for j in range(cols):
            neighbors = 0

            # Check all 8 neighboring cells
            for r in range(max(0, i - 1), min(rows, i + 2)):
                for c in range(max(0, j - 1), min(cols, j + 2)):
                    
                    if (r, c) != (i, j):
                        neighbors += matrix[r][c]

            # Apply Game of Life rules
            if matrix[i][j] == 1:
                if neighbors == 2 or neighbors == 3:
                    new_row.append(1)
                else:
                    new_row.append(0)
            else:
                if neighbors == 3:
                    new_row.append(1)
                else:
                    new_row.append(0)

        result.append(new_row)

    return result
