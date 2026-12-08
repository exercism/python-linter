""" implement module for building flower board (minesweeper) """

def annotate(garden):
    """
    generate board values based on neighbor counts 
    use coordinates to determine neighbors
    """

    # check uneven rows
    if any(len(item) != len(garden[0]) for item in garden):
        raise ValueError('The board is invalid with current input.')

    new_board = []

    for index_row, row in enumerate(garden):
        new_board.append('')
        for index_pos, square in enumerate(row):
            if square == ' ':
                flower_count = count_flowers(garden, [index_row, index_pos])
                if flower_count: # don't write zeros into board
                    new_board[index_row] += str(flower_count)
                else:
                    new_board[index_row] += ' '
            elif square == '*':
                new_board[index_row] += '*'
            else:
                raise ValueError('The board is invalid with current input.')
    
    return new_board

def count_flowers(garden, coordinates):
    """fn to generate count for a specific board square """
    flower_count = 0

    for row_index in range(coordinates[0]-1, coordinates[0]+2):
        if row_index < 0: # skip row if out-of-index
            continue

        for col_index in range(coordinates[1]-1, coordinates[1]+2):
            if col_index < 0: # skip col if out-of-index
                continue

            try:
                if garden[row_index][col_index] == '*':
                    flower_count += 1
            finally:
                continue

    return flower_count