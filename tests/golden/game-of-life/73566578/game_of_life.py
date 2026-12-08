def get_neighbours(grid, row, col):
    neighbours = []
    for dr in range(-1, 2):
        for dc in range(-1, 2):
            if dr == 0 and dc == 0:
                continue
            r = row + dr
            c = col + dc
            if 0 <= r < len(grid) and 0 <= c < len(grid[r]):
                neighbours.append((r, c))
    return neighbours
def tick(matrix):
    allowed="01"
    
    if matrix==[]:
        return matrix
    # Function body starts here
    
    h= len(matrix)
    
    w=len(matrix[0])
    result = []
    for row in range(len(matrix)):
        new_row = []
        for col in range(len(matrix[row])):
            if matrix[row][col] == "*":
                new_row += "*"
            else:
                count = 0
                for r, c in get_neighbours(matrix, row, col):
                    if matrix[r][c] == 1:
                        count += 1        
                if count== 2 or count==3:
                    if matrix[row][col]==1:
                        new_row.append(1)

                    else:
                        if count==3:
                            new_row.append(1)
                        else:
                            new_row.append(0)
                else:
                    new_row.append(0) 
        result.append(new_row)
    return result
    pass

