def gamestate(board):
    x_count = sum(row.count("X") for row in board)
    o_count = sum(row.count("O") for row in board)

    if o_count > x_count:
        raise ValueError("Wrong turn order: O started")
    if x_count > o_count + 1:
        raise ValueError("Wrong turn order: X went twice")

    lines = [list(row) for row in board]
    lines += [[board[r][c] for r in range(3)] for c in range(3)]
    lines.append([board[i][i] for i in range(3)])
    lines.append([board[i][2 - i] for i in range(3)])

    x_wins = any(line == ["X"] * 3 for line in lines)
    o_wins = any(line == ["O"] * 3 for line in lines)

    if (
        (x_wins and o_wins)
        or (x_wins and x_count != o_count + 1)
        or (o_wins and x_count != o_count)
    ):
        raise ValueError("Impossible board: game should have ended after the game was won")

    if x_wins or o_wins:
        return "win"
    if x_count + o_count == 9:
        return "draw"
    return "ongoing"