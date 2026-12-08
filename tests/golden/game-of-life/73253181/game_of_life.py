def is_cell_alive(x,y,matrix):
    if x == -1 or x >= len(matrix[0]): 
        return 0
    if y == -1 or y >= len(matrix): 
        return 0
    return matrix[y][x]

def neighbor_count(x,y,matrix):
    count = 0
    count += is_cell_alive(x-1,y-1,matrix)
    count += is_cell_alive(x-1,y,matrix)
    count += is_cell_alive(x-1,y+1,matrix)
    count += is_cell_alive(x,y-1,matrix)
    count += is_cell_alive(x,y+1,matrix)
    count += is_cell_alive(x+1,y-1,matrix)
    count += is_cell_alive(x+1,y,matrix)
    count += is_cell_alive(x+1,y+1,matrix)
    return count

def calculate_cell_state(x,y,matrix):
    is_alive = matrix[y][x]
    alive_neighbors = neighbor_count(x,y,matrix)
    if is_alive == 1 and 2 <= alive_neighbors <= 3:
        return 1
    if is_alive == 0 and alive_neighbors == 3:
        return 1
    return 0

def calculate_grid_size(matrix):
    x = 0
    y = 0

    y = len(matrix)
    if y == 0 : 
        return [0,0]
    x = len(matrix[0])
    
    return [x,y]

from copy import copy, deepcopy

def tick(matrix):
    grid_size = calculate_grid_size(matrix)
    new_matrix = deepcopy(matrix)
    for x in range(grid_size[0]):
        for y in range(grid_size[1]):
            new_matrix[y][x] = calculate_cell_state(x,y,matrix)
    return new_matrix