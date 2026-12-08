def saddle_points(matrix):
    candidates_row = set()
    candidates_col = set()
    transposed_matrix = zip(*matrix)

    if len(matrix) > 0:
        proper_size = len(matrix[0])
        for row in matrix:
            if len(row) != proper_size:
                raise ValueError("irregular matrix")
    
    for row_key, row in enumerate(matrix):
        max_in_row = 0
        for item in row:
            if item > max_in_row:
                max_in_row = item
        for key, item in enumerate(row):
            if item == max_in_row:
                candidates_row.add((row_key+1, key+1))
    
    for col_key, col in enumerate(transposed_matrix):
        min_in_col = 10000000
        for item in col:
            if item < min_in_col:
                min_in_col = item
        for key, item in enumerate(col):
            if item == min_in_col:
                candidates_col.add((key+1, col_key+1))

    return [{"row" : point[0], "column" : point[1]} for point in list(candidates_col.intersection(candidates_row))]
