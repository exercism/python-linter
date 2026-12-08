WINNING_LIST = [
    (0, 1, 2),
    (3, 4, 5),
    (6, 7, 8),
    (0, 3, 6),
    (1, 4, 7),
    (2, 5, 8),
    (0, 4, 8),
    (2, 4, 6)
]

def gamestate(board):
    flatten_board = [cell for row in board for cell in row]
    count_X = flatten_board.count("X")
    count_O = flatten_board.count("O")
    empty_cells = flatten_board.count(" ")

    if count_O > count_X:
        raise ValueError("Wrong turn order: O started")

    if count_X not in (count_O, count_O + 1):
        raise ValueError("Wrong turn order: X went twice")

    winner = set()
    for win_index in WINNING_LIST:
        cells = [flatten_board[index] for index in win_index]
        if len(set(cells)) == 1 and cells[0] in ("X", "O"):
            winner.add(cells[0])

    if len(winner) == 2:
        raise ValueError("Impossible board: game should have ended after the game was won")

    if ("X" in winner and count_X != count_O + 1) or ("O" in winner and count_X != count_O):
        raise ValueError("Impossible board: game should have ended after the game was won")

    if winner:
        return "win"
    
    if empty_cells and not len(winner):
        return "ongoing"

    return "draw"