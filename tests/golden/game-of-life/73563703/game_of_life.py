def tick(matrix):
    new_matrix = []

    for x in range(len(matrix)):
        row = []

        for y in range(len(matrix[0])):
            cell = matrix[x][y]
            count = 0

            for i in range(-1, 2):
                for j in range(-1, 2):

                    if i == 0 and j == 0:
                        continue

                    if 0 <= x+i < len(matrix) and 0 <= y+j < len(matrix[0]):
                        if matrix[x+i][y+j] == 1:
                            count += 1

            if cell == 1:
                if count == 2 or count == 3:
                    row.append(1)
                else:
                    row.append(0)

            else:
                if count == 3:
                    row.append(1)
                else:
                    row.append(0)

        new_matrix.append(row)

    return new_matrix