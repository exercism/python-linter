from enum import StrEnum


class State(StrEnum):
    ONGOING = "ongoing"
    DRAW = "draw"
    WIN = "win"


# fmt: off
LINES = [
    [(0,0), (0,1), (0,2)],
    [(1,0), (1,1), (1,2)],
    [(2,0), (2,1), (2,2)],
    [(0,0), (1,0), (2,0)],
    [(0,1), (1,1), (2,1)],
    [(0,2), (1,2), (2,2)],
    [(0,0), (1,1), (2,2)],
    [(2,0), (1,1), (0,2)],
]
# fmt: on


def gamestate(board: list[str]) -> State:
    """Оценить текущее состояние игры в крестики-нолики

    board - доска 3x3 с значениями из ("X","O"," ")
    """
    count_x, count_o = 0, 0
    for row in range(3):
        for col in range(3):
            cell = board[row][col]
            if cell == "X":
                count_x += 1
            elif cell == "O":
                count_o += 1

    if count_x - count_o == 2:
        raise ValueError("Wrong turn order: X went twice")
    if count_x - count_o < 0:
        raise ValueError("Wrong turn order: O started")

    win_x, win_o = False, False
    for j in range(len(LINES)):
        chars = []
        for i in range(3):
            r = LINES[j][i][0]
            c = LINES[j][i][1]
            chars.append(board[r][c])
        line = "".join(chars)
        if line == "XXX":
            win_x = True
        if line == "OOO":
            win_o = True

    if (win_x and win_o) or (win_x and (count_x - count_o != 1)) or (win_o and (count_x - count_o != 0)):
        raise ValueError("Impossible board: game should have ended after the game was won")
    elif win_x or win_o:
        return State.WIN

    if count_x + count_o == 9:
        return State.DRAW
    return State.ONGOING