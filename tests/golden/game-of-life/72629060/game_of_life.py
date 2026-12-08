"""
doc
"""
def tick(matrix):
    """
    Any live cell with two or three live neighbors lives on.
    Any dead cell with exactly three live neighbors becomes a live cell.
    All other cells die or stay dead.
    """
    new_matrix = []

    for vert_index, row in enumerate(matrix):
        new_row = []
        for horz_index, cell in enumerate(row):

            living_neighbours = 0
            for x_neighbour in range(-1, 2):
                for y_neighbour in range(-1, 2):
                    if x_neighbour == y_neighbour and x_neighbour == 0:
                        continue

                    if vert_index + y_neighbour < 0 or horz_index + x_neighbour < 0:
                        continue
                        
                    try:
                        if matrix[vert_index + y_neighbour][horz_index + x_neighbour] == 1:
                           living_neighbours += 1

                    except IndexError:
                        continue

            if False and vert_index == 0 and horz_index == 0:
                return (vert_index, horz_index, living_neighbours)

            if cell == 1 and living_neighbours in {2, 3}:
                cell = 1

            elif cell == 0 and living_neighbours == 3:
                cell = 1

            else:
                cell = 0

            new_row.append(cell)

        new_matrix.append(new_row)

    return new_matrix
