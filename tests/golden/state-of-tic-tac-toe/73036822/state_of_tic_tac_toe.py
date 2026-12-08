def gamestate(board: list[list]) -> str:
    
    output =[]
    for line in board:
        output.append(list(line))

    x_moves= sum(item.count('X') for item in output)
    o_moves = sum(item.count('O') for item in output)

    if (x_moves - o_moves) >=2:
        raise ValueError("Wrong turn order: X went twice")

    if o_moves> x_moves:
        raise ValueError("Wrong turn order: O started")
    

    vertical_output = list(zip(*output))
    [a,_,f],[_,b,_],[d,_,c]=output

    output.extend([[a,b,c],[f,b,d]])

    for item in vertical_output:
        output.append(list(item))

    x_win = False
    o_win = False
    
    for item in output:
        if item.count('X')==3:
            x_win= True
        elif item.count('O')==3:
            o_win = True
        else:
            continue

    
    
    if x_win and o_win:
        raise ValueError("Impossible board: game should have ended after the game was won")

    if x_win and x_moves==o_moves:
        raise ValueError("Impossible board: game should have ended after the game was won")

    if o_win and x_moves>o_moves:
        raise ValueError("Impossible board: game should have ended after the game was won")

    if x_win or o_win:
        return "win"
    if x_moves + o_moves ==9:
        return "draw"
    else:
        return "ongoing"
