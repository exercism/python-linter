def tick(matrix):
    if matrix == []:
        return []
    number_of_rows = len(matrix)
    number_of_columns = len(matrix[0])
    next_matrix = [[0] * number_of_columns for _ in range(number_of_rows)]

    for index,value in enumerate(matrix):
        matrix[index].insert(0, 0)
        matrix[index].append(0)

    matrix.insert(0,(number_of_columns+2)*[0])
    matrix.append((number_of_columns+2)*[0])

    for row_num in range(1,number_of_rows+1):
        for col_num in range(1,number_of_columns+1):
            neighbour = matrix[row_num-1][col_num-1] + matrix[row_num-1][col_num] + matrix[row_num-1][col_num+1] + matrix[row_num][col_num - 1] + matrix[row_num][col_num+1] + matrix[row_num+1][col_num-1] +matrix[row_num+1][col_num] +matrix[row_num+1][col_num+1]
            if matrix[row_num][col_num] == 1 and neighbour in (2, 3):
                next_matrix[row_num-1][col_num-1] = 1
            elif matrix[row_num][col_num] == 0 and neighbour == 3:
                next_matrix[row_num-1][col_num-1] = 1
            else:
                next_matrix[row_num-1][col_num-1] = 0

    return next_matrix
