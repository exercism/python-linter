"""Saddle Points"""
def saddle_points(matrix):
    """Returns list of potential candidates"""
    candidates = []
    if len(matrix) > 0:
        row_len = len(matrix[0])
    for row_ind, row in enumerate(matrix):
        if len(row) != row_len:
            raise ValueError("irregular matrix")
        largest = max(row)
        for col_ind, col in enumerate(row):
            if col == largest:
                smallest = min([matrix[ind][col_ind] for ind in range(len(matrix))])
                if smallest == largest:
                    candidates.append({"row": row_ind+1, "column": col_ind+1})

    return candidates    
