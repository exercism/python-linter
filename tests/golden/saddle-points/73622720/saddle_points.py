def saddle_points(matrix):
    if not matrix:
        return []

    row_length = len(matrix[0])

    # Check whether the matrix is rectangular
    for row in matrix:
        if len(row) != row_length:
            raise ValueError("irregular matrix")

    if row_length == 0:
        return []

    result = []

    for r in range(len(matrix)):
        row_max = max(matrix[r])

        for c in range(row_length):
            col_min = min(matrix[i][c] for i in range(len(matrix)))

            if matrix[r][c] == row_max and matrix[r][c] == col_min:
                result.append({
                    "row": r + 1,
                    "column": c + 1
                })

    return result
