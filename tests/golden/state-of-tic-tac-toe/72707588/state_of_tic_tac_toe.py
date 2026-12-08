def gamestate(board):
    turn_count = dict()
    turn_count.setdefault("X", 0)
    turn_count.setdefault("O", 0)
    turn_count.setdefault(" ", 0)
    for row in board:
        for column in row:
            turn_count[column] += 1
    if turn_count["O"] > turn_count["X"]:
        raise ValueError("Wrong turn order: O started")
    if turn_count["X"] - turn_count["O"] == 2:
        raise ValueError("Wrong turn order: X went twice")
    if x_win(board) and o_win(board):
        raise ValueError("Impossible board: game should have ended after the game was won")
    if turn_count["X"] > turn_count["O"]:
        if o_win(board):
            raise ValueError("Impossible board: game should have ended after the game was won")
    if turn_count["X"] == turn_count["O"]:
        if x_win(board):
            raise ValueError("Impossible board: game should have ended after the game was won")
    if x_win(board) or o_win(board):
        return "win"

    if not (x_win(board) or o_win(board)) and (turn_count["X"] != 5 or turn_count["O"] != 4):
        return "ongoing"

    return "draw"
    
def x_win(board):
    for row in range(3):
        if not "O" in board[row] and not " " in board[row]:
            return True

    for column in range(3):
        columns = ""
        for row in range(3):
            columns += board[row][column]
        if not "O" in columns and not " " in columns:
            return True
            
    first_diagonal = "".join([board[0][0], board[1][1], board[2][2]])
    second_diagonal = "".join([board[0][2], board[1][1], board[2][0]])
    
    if not "O" in first_diagonal and not " " in first_diagonal:
        return True
    if not "O" in second_diagonal and not " " in second_diagonal:
        return True

    return False

def o_win(board):
    for row in range(3):
        if not "X" in board[row] and not " " in board[row]:
            return True

    for column in range(3):
        columns = ""
        for row in range(3):
            columns += board[row][column]
        if not "X" in columns and not " " in columns:
            return True

    first_diagonal = "".join([board[0][0], board[1][1], board[2][2]])
    second_diagonal = "".join([board[0][2], board[1][1], board[2][0]])
    
    if not "X" in first_diagonal and not " " in first_diagonal:
        return True
    if not "X" in second_diagonal and not " " in second_diagonal:
        return True
        
    return False