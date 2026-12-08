def gamestate(board):
    board_string = "".join(board)
    exes_count, ohs_count = board_string.count("X"), board_string.count("O")
    
    if exes_count - ohs_count > 1:
        raise ValueError('Wrong turn order: X went twice')
        
    if ohs_count > exes_count:
        raise ValueError("Wrong turn order: O started")
        
    ex_won = False
    oh_won = False
    
    if board[0][0] == board[1][1] == board[2][2] or board[2][0] == board[1][1] == board[0][2]:
        if board[1][1] == "X":
            ex_won = True
        if board[1][1] == "O":
            oh_won = True
    
    for n in (0,1,2):
        if board[0][n] == board[1][n] == board[2][n]:
            if board[0][n] == "X":
                ex_won = True
            if board[0][n] == "O":
                oh_won = True
                
    for row in board:
        if row == "XXX":
            ex_won = True
        if row == "OOO":
            oh_won = True
                
    if ex_won and oh_won or ex_won and ohs_count >= exes_count or oh_won and exes_count>ohs_count:
        raise ValueError("Impossible board: game should have ended after the game was won")
    elif ex_won or oh_won:
        return "win"
    elif exes_count+ohs_count == 9:
        return "draw"
    else:
        return "ongoing"