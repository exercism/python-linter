from itertools import cycle
RIGHT, DOWN, LEFT, UP  = (0, 1), (1, 0), (0, -1), (-1, 0)

def spiral_matrix(size):
    matrix, deltas, row, col  = [[None] * size for _ in range(size)], cycle((RIGHT, DOWN, LEFT, UP)), 0, 0, 
    delta_row, delta_col = next(deltas)

    for num in range(1, size**2 + 1):
        matrix[row][col] = num
        if (not 0 <= row + delta_row < size or not 0 <= col + delta_col < size or matrix[row + delta_row][col + delta_col] is not None):
            delta_row, delta_col = next(deltas)
        row, col = row + delta_row, col + delta_col

    return matrix