def gamestate(board):
    """This function returns the state of a tic-tac-toe game based on a given board 
    and returns the state 'ongoing', 'draw' or 'win'. 
    Assume that X starts. 

    Input: 
    board with 3 strings

    Output: 
    'ongoing', 'draw', 'win'

    Errors:
    If the given board is invalid
    - The given board cannot be reached when turns are taken in the correct order (X starts). 
    - The game was played after it already ended. 
    """
    
    # Count X and O
    x_count = sum(row.count("X") for row in board)
    o_count = sum(row.count("O") for row in board)

    # Check turn order
    if o_count > x_count:
        raise ValueError("Wrong turn order: O started")

    if x_count > o_count + 1:
        raise ValueError("Wrong turn order: X went twice")

    # Get all rows, columns and diagonals
    # rows and columns (zip(*board) transpose the matrix board)
    # example: board = ["X O"," XO","OXX"]
    lines = list(board) + list(zip(*board))
    # diagonals as 2 elements in lines
    lines.append([board[i][i] for i in range(3)])
    lines.append([board[i][2-i] for i in range(3)])
    """result: 
    [
    'X O',
    ' XO',
    'OXX',

    ('X', ' ', 'O'),
    (' ', 'X', 'X'),
    ('O', 'O', 'X'),

    ['X', 'X', 'X'],  # Diagonale \
    ['O', 'X', 'O']   # Diagonale /
    ]
    """
    
    # Check for winners
    x_win = any(set(line) == {"X"} for line in lines)
    o_win = any(set(line) == {"O"} for line in lines)

    # Check impossible games
    if x_win and o_win:
        raise ValueError("Impossible board: game should have ended after the game was won")

    if x_win and x_count != o_count + 1:
        raise ValueError("Impossible board: game should have ended after the game was won")

    if o_win and x_count != o_count:
        raise ValueError("Impossible board: game should have ended after the game was won")

    # Return game state
    if x_win or o_win:
        return "win"

    if x_count + o_count == 9:
        return "draw"

    return "ongoing"


"""def gamestate(board):
    This function returns the state of a tic-tac-toe game based on a given board 
    and returns the state 'ongoing', 'draw' or 'win'. 
    Assume that X starts. 

    Input: 
    board with 3 strings

    Output: 
    'ongoing', 'draw', 'win'

    Errors:
    If the given board is invalid
    - The given board cannot be reached when turns are taken in the correct order (X starts). 
    - The game was played after it already ended. 
    

    x_count = sum(row.count("X") for row in board)
    o_count = sum(row.count("O") for row in board)

    board_input_list = [list(row) for row in board]
    
    # If player O goes before player X.
    if o_count > x_count:
        raise ValueError("Wrong turn order: O started")

    # If player X goes twice
    if x_count > o_count+1: 
        raise ValueError("Wrong turn order: X went twice")

    # 3 in a row
    x_row = any(set(row) == {"X"} for row in board)
    o_row = any(set(row) == {"O"} for row in board)

    # 3 in a column
    x_column = False
    o_column = False

    Transpose a matrix: A_transpose = [list(x) for x in zip(*A)]

    # column check:
    for column in range(0,3):
        draw_x = 0
        draw_o = 0
        for row in range(0,3):
            if board_input_list[row][column] == "X":
                draw_x += 1
            if board_input_list[row][column] == "O":
                draw_o += 1
        if draw_x == 3: 
            x_column = True
        if draw_o == 3: 
            o_column = True

    # diagonal: \ left_right, / right_left
    diag_left_right = [board_input_list[index][index] for index in range(0,3)]
    diag_right_left = [board_input_list[2-index][index] for index in range(0,3)]

    x_diag = (diag_left_right == ["X"] * 3 or diag_right_left == ["X"] * 3)

    o_diag = (diag_left_right == ["O"] * 3 or diag_right_left == ["O"] * 3)

    # game state:
    # Combine winning conditions
    x_win = x_row or x_column or x_diag
    o_win = o_row or o_column or o_diag
    
    if x_win and o_win:
        raise ValueError("Impossible board: game should have ended after the game was won")
    # Check if the game continued after a win
    if x_win and x_count != o_count + 1:
        raise ValueError("Impossible board: game should have ended after the game was won")
    if o_win and x_count != o_count:
        raise ValueError("Impossible board: game should have ended after the game was won")
    
    if x_win ^ o_win:
        return "win"
    if x_count + o_count == 9:
        return "draw"
    return "ongoing"
"""