
def tick(matrix):
    if not matrix:
        return []

    rows = len(matrix)
    cols = len(matrix[0])

    next_generation = []

    for r in range(rows):
        new_row = []

        for c in range(cols):
            live_neighbors = 0

            # Check all eight neighboring positions
            for i in range(-1, 2):
                for j in range(-1, 2):

                    # Skip the current cell
                    if i == 0 and j == 0:
                        continue

                    neighbor_row = r + i
                    neighbor_col = c + j

                    # Check whether the neighbor is inside the grid
                    if (0 <= neighbor_row < rows and
                            0 <= neighbor_col < cols):

                        live_neighbors += matrix[neighbor_row][neighbor_col]

            # Apply Game of Life rules
            if matrix[r][c] == 1:
                if live_neighbors == 2 or live_neighbors == 3:
                    new_row.append(1)
                else:
                    new_row.append(0)
            else:
                if live_neighbors == 3:
                    new_row.append(1)
                else:
                    new_row.append(0)

        next_generation.append(new_row)

    return next_generation


# Example tests
matrix = [
    [0, 1, 0],
    [0, 1, 0],
    [0, 1, 0]
]

print(tick(matrix))
# [[0, 0, 0],
#  [1, 1, 1],
#  [0, 0, 0]]


matrix = [
    [1, 1],
    [1, 0]
]

print(tick(matrix))
# [[1, 1],
#  [1, 1]]
