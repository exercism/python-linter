def annotate(garden):
    if not garden:
        return []
    if not all(isinstance(row, str) for row in garden):
        raise ValueError("The board is invalid with current input.")
    if len(set(len(row) for row in garden)) > 1:
        raise ValueError("The board is invalid with current input.")
    for row in garden:
        for character in row:
            if character not in (" ", "*"):
                raise ValueError("The board is invalid with current input.")
    rows = len(garden)
    cols = len(garden[0])
    result = [list(row) for row in garden]
    directions = [
        (-1,-1), (-1, 0), (-1, 1), #top
        (0,-1),           (0, 1), #same row
        (1, -1), (1, 0), (1, 1) #bottom row
    ]
    for i in range(rows):
        for j in range(cols):
            if garden[i][j] == " ":
                flower_count = 0
                for dx, dy in directions:
                    ni, nj = i + dx, j + dy
                    if 0 <= ni < rows and 0 <= nj < cols:
                        if garden[ni][nj] == "*":
                            flower_count += 1
                if flower_count > 0:
                    result[i][j] = str(flower_count)
    return ["".join(row) for row in result]
    
    
