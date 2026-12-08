def saddle_points(matrix):
    result = []
    if not matrix:
        return result
    matrix_row_length = len(set([len(row) for row in matrix]))
    if matrix_row_length > 1:
        raise ValueError("irregular matrix")
    
    transposed_matrix = [list(row) for row in zip(*matrix)]
    for row_index,row in enumerate(matrix):
        temp_max = max(row)
        max_list = [(num,index) for index,num in enumerate(row) if num == temp_max]
        for num,col_index in max_list:
            if min(transposed_matrix[col_index]) == num:
                result.append({'row':row_index+1,'column':col_index+1})
    return result
        
        
