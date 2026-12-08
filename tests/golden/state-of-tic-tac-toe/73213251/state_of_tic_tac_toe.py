def gamestate(board):
    board_list = [[c for c in row] for row in board]
    word = ""
    for c in board:
        word += c

    if word.count("O") > word.count("X"):
        raise ValueError("Wrong turn order: O started")
    if word.count("X") > word.count("O") + 1:
        raise ValueError("Wrong turn order: X went twice")

    def check_win(matrix):
        win_list = []
        #가로
        for i in range(3):
            check_list = []
            for j in range(3):
                check_list.append(matrix[i][j])
            if check_list[0] != " " and check_list[0] == check_list[1] == check_list[2]:
                win_list.append(check_list[0])
        #세로
        for i in range(3):
            check_list = []
            for j in range(3):
                check_list.append(matrix[j][i])
            if check_list[0] != " " and check_list[0] == check_list[1] == check_list[2]:
                win_list.append(check_list[0])
        #대각선
        if matrix[0][0] != " " and matrix[0][0] == matrix[1][1] == matrix[2][2]:
            win_list.append(matrix[0][0])
        if matrix[0][2] != " " and matrix[0][2] == matrix[1][1] == matrix[2][0]:
            win_list.append(matrix[0][2])
        return win_list

    win_list = set(check_win(board_list))

    if "X" in win_list and "O" in win_list:
        raise ValueError("Impossible board: game should have ended after the game was won")
    if "O" in win_list and word.count("X") > word.count("O"):
        raise ValueError("Impossible board: game should have ended after the game was won")
    if "X" in win_list and word.count("X") == word.count("O"):
        raise ValueError("Impossible board: game should have ended after the game was won")
    if len(win_list) == 1:
        return "win"
    if len(word.replace(" ", "")) == 9:
        return "draw"
    return "ongoing"