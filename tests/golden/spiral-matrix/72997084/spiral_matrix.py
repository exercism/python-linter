from enum import Enum

class Direction(Enum):
    RIGHT = 1,
    DOWN = 2,
    LEFT = 3,
    UP = 4,

def spiral_matrix(size):
    if size < 1:
        return []

    output = [[0 for _ in range(size)] for _ in range(size)]
    state = Direction.RIGHT
    count = 1
    row = 0
    col = 0
    output[row][col] = count
    while count < size**2:

        match state:
            case Direction.RIGHT:
                if col + 1 < size and output[row][col+1] == 0:
                    col = col + 1
                    count = count + 1
                else:
                    state = Direction.DOWN
            case Direction.DOWN:
                if row + 1 < size and output[row+1][col] == 0:
                    row = row + 1
                    count = count + 1
                else:
                    state = Direction.LEFT
            case Direction.LEFT:
                if col - 1 > -1 and output[row][col-1] == 0:
                    col = col - 1
                    count = count + 1
                else:
                    state = Direction.UP
            case Direction.UP:
                if row - 1 > -1 and output[row-1][col] == 0:
                    row = row - 1
                    count = count + 1
                else:
                    state = Direction.RIGHT
        output[row][col] = count

    return output


print(spiral_matrix(3))
