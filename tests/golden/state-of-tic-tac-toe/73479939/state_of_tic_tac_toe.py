"""Exercism - State of Tic-Tac-Toe @ https://exercism.org/tracks/python/exercises/state-of-tic-tac-toe"""

def gamestate(board):
    """Check Tic-Tac-Toe game state."""

    x_count = sum(row.count("X") for row in board)
    o_count = sum(row.count("O") for row in board)
    empty_count = sum(row.count(" ") for row in board)

    if o_count > x_count:
        raise ValueError("Wrong turn order: O started")
    if x_count > o_count + 1:
        raise ValueError("Wrong turn order: X went twice")

    # Collect all winning lines
    lines = list(board)

    # Columns
    for index in range(3):
        lines.append("".join(board[row][index] for row in range(3)))

    # Diagonals
    lines.append("".join(board[i][i] for i in range(3)))
    lines.append("".join(board[i][2 - i] for i in range(3)))

    # Check winners
    x_wins = "XXX" in lines
    o_wins = "OOO" in lines

    # Validate winners
    if (
        (x_wins and o_wins)
        or (x_wins and x_count != o_count + 1)
        or (o_wins and x_count != o_count)
    ):
        raise ValueError("Impossible board: game should have ended after the game was won")

    if x_wins or o_wins:
        return "win"

    return "ongoing" if empty_count > 0 else "draw"
