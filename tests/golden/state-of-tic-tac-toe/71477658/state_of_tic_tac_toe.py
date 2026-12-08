def gamestate(board):
    win = 0

    dif = check_corect_order(board)
    if dif == -1:
        raise ValueError("Wrong turn order: O started")
    elif dif == 2:
        raise ValueError("Wrong turn order: X went twice")
    elif dif != 0:
        ValueError("Impossible board: game should have ended after the game was won")
        
    for row in board:
        if check_row(row):
            win += 1
    for i in list(range(3)):
        if check_col(board[0][i], board[1][i], board[2][i]):
            win += 1
    if check_dia(board):
        win += 1

    if win > 1 and both_won(board):
        raise ValueError("Impossible board: game should have ended after the game was won")

    if win == 1 or (win > 1 and dif == 1):
        return "win"
    if win > 1 and dif != 1:
        raise ValueError("Impossible board: game should have ended after the game was won")

    if check_full(board):
        return "draw"
    return "ongoing"
            
def check_row(row: str) -> bool:
    if " " in row:
        return False
    if row[0] == row[1] == row[2]:
        return True
    return False

def check_col(a, b, c) -> bool:
    if " " in [a, b, c]:
        return False
    if a == b == c:
        return True
    return False

def check_dia(matrix) -> bool:
    if matrix[1][1] == " ":
        return False
    if matrix[0][0] == matrix [1][1] == matrix[2][2]:
        return True
    if matrix[0][2] == matrix [1][1] == matrix[2][0]:
        return True
    return False

def check_full(matrix) -> bool:
    for row in matrix:
        if " " in row:
            return False
    return True

def check_corect_order(matrix):
    x_num = 0
    o_num = 0
    for row in matrix:
        x_num += row.count("X")
        o_num += row.count("O")
    return x_num - o_num

def both_won(matrix):
    x_win = 0
    o_win = 0
    for row in matrix:
        if row[0] == row[1] == row[2] == "X":
            x_win += 1
        if row[0] == row[1] == row[2] == "O":
            o_win += 1
    if x_win == o_win:
        return True
    return False