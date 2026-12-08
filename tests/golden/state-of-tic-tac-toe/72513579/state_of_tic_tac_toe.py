def gamestate(board):
    x_count = sum([sum([letter == 'X' for letter in letters]) for letters in board])
    o_count = sum([sum([letter == 'O' for letter in letters]) for letters in board])
    x_wins = player_wins(board, 'X')
    o_wins = player_wins(board, 'O')
    if o_count > x_count:
        raise ValueError('Wrong turn order: O started')
    if x_count > o_count + 1:
        raise ValueError('Wrong turn order: X went twice')
    if x_wins and o_wins:
        raise ValueError('Impossible board: game should have ended after the game was won')
    if (x_wins and o_count >= x_count) or (o_wins and x_count > o_count):
        raise ValueError('Impossible board: game should have ended after the game was won')
        
    if x_wins or o_wins:
        return 'win'
    elif x_count + o_count == 9:
        return 'draw'
    else:
        return 'ongoing'
    
def player_wins(board, symbol):
    horizontal = any([sum([letter == symbol for letter in letters])==3 for letters in board])
    vertical = any([all([board[i][j] == symbol for i in range(0,3)]) for j in range(0,3)])
    diagonal = all([board[i][i] == symbol for i in range(0,3)])
    diagonal = diagonal or all([board[i][2-i] == symbol for i in range(0,3)])
    return horizontal or vertical or diagonal