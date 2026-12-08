"""
Creates matrix with spiral values from 1 to size * size
"""

def spiral_matrix(size):
    """
    Creates matrix with spiral values from 1 to size * size

    Args:
        size (_type_): _description_

    Returns:
        _type_: _description_
    """
    if size == 0: return []
    if size == 1: return[[1]]

    spiral = [list(range(1,size + 1))]
    [spiral.append([None] * size) for _ in range(size - 1)]

    moves = [[0,1],[1,0],[0,-1],[-1,0]]
    move = 1
    column,row = 0,size - 1
    values = list(range(size + 1, (size*size) + 1))

    while values:
        value = values.pop(0)
        column += moves[move % 4][0]
        row += moves[move % 4][1]

        spiral[column][row] = value

        if move % 2 == 1:
            if 0 < column == size - 1 or spiral[column + moves[move % 4][0]][row] != None:
                move += 1
                continue
        else:
            if 0 < row == size - 1 or spiral[column][row + moves[move % 4][1]] != None:
                move += 1
                continue

    return spiral
