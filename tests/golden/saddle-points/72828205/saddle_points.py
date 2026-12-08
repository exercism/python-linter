"""module"""
def saddle_points(matrix: list) -> list:
    """function"""
    if len(set([len(row) for row in matrix])) > 1:
        raise ValueError("irregular matrix")
    results = []
    for row_index, row in enumerate(matrix):
        for col_index, col in enumerate(row):
            if col == max(row):
                for i in range(len(matrix)):
                    if col > matrix[i][col_index]:
                        break
                else:
                    results.append({"row": row_index + 1, "column": col_index + 1})
    return results

if __name__ == "__main__":
    print(saddle_points([[9, 8, 7, 8], [5, 3, 2, 4], [6, 6, 7, 1]]))
    # [{"row": 2, "column": 1}]
