
def saddle_points(matrix):
    # Handle empty matrix
    if not matrix:
        return []

    # Check for irregular matrix
    cols = len(matrix[0])

    for row in matrix:
        if len(row) != cols:
            raise ValueError("irregular matrix")

    result = []

    # Check every element
    for i in range(len(matrix)):
        for j in range(cols):

            # Largest value in the row
            if matrix[i][j] == max(matrix[i]):

                # Smallest value in the column
                column = [matrix[r][j] for r in range(len(matrix))]

                if matrix[i][j] == min(column):
                    result.append({"row": i + 1, "column": j + 1})

    return result
