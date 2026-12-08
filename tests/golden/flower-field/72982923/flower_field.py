def annotate(garden):
    if not garden:
        return []

    ancho_esperado = len(garden[0])

    for row in garden:
        if len(row) != ancho_esperado:
            raise ValueError('The board is invalid with current input.')
    for char in row:
        if char not in ('*', ' '):
            raise ValueError('The board is invalid with current input.')

    board_list = [list(row) for row in garden]
    filas = len(board_list)
    columnas = len(board_list[0])

    for r in range(filas):
        for c in range(columnas):
            if board_list[r][c] == ' ':
                count = 0
                for dr in (-1, 0, 1):
                    for dc in (-1, 0, 1):
                        if dr == 0 and dc == 0:
                            continue 
                        nr, nc = r + dr, c + dc
            
                        if 0 <= nr < filas and 0 <= nc < columnas:
                            if board_list[nr][nc] == '*':
                                count += 1
                if count > 0:
                    board_list[r][c] = str(count)
    return [''.join(row) for row in board_list]

        
        
        
