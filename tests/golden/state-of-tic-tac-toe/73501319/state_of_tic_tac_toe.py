def gamestate(board):
    count_x = sum(row.count("X") for row in board)
    count_o = sum(row.count("O") for row in board)

    if count_o > count_x:
        raise ValueError("Wrong turn order: O started")
    if count_x > count_o + 1:
        raise ValueError("Wrong turn order: X went twice")

    lines = (
        list(board)
        + ["".join(board[r][c] for r in range(3)) for c in range(3)]
        + [
            "".join(board[i][i] for i in range(3)),
            "".join(board[i][2 - i] for i in range(3)),
        ]
    )

    x_won = "XXX" in lines
    o_won = "OOO" in lines

    if (
        (x_won and o_won)
        or (x_won and count_x == count_o)
        or (o_won and count_x > count_o)
    ):
        raise ValueError(
            "Impossible board: game should have ended after the game was won"
        )

    if x_won or o_won:
        return "win"
    if count_x + count_o == 9:
        return "draw"
    return "ongoing"