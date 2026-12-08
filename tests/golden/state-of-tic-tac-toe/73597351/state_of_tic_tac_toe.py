def gamestate(board):
    content = "".join(board)

    x_count = content.count("X")
    o_count = content.count("O")

    if o_count > x_count:
        raise ValueError("Wrong turn order: O started")
    if x_count - o_count >1:
        raise ValueError("Wrong turn order: X went twice")

    lines = list(board)

    for i in range(3):
        lines.append(
            (board[0][i], board[1][i], board[2][i])
        )

    lines.append((board[0][0], board[1][1], board[2][2]))
    lines.append((board[0][2], board[1][1], board[2][0]))

    x_win = any(a == b == c == "X" for a,b,c in lines)
    o_win = any(a == b == c == "O" for a,b,c in lines)

    if (
        (x_win and o_win)
        or (x_win and x_count == o_count)
        or (o_win and x_count > o_count)
    ):
        raise ValueError(
            "Impossible board: game should have ended after the game was won"
        )
    if x_win or o_win :
        return "win"
        
    if x_count + o_count == 9:
        return "draw"
        
    return "ongoing"