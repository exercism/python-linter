def rectangles(strings):
    if (strings == []) or (strings == [""]) or (strings == [" "]):
        return 0

    n_row = len(strings)
    n_column = len(strings[0])

    count = 0
    for r1 in range(n_row-1):
        for r2 in range(r1+1, n_row):
            for c1 in range(n_column-1):
                for c2 in range(c1+1, n_column):
                    if isRectangle(strings, r1,r2,c1,c2):
                        count += 1
    return count

def isRectangle(strings, r1,r2,c1,c2):
    if not (strings[r1][c1] == "+" and strings[r1][c2] == "+" and
    strings[r2][c1] == "+" and strings[r2][c2] == "+"):
        return False
        
    for row_index in range(r1, r2+1):
        if strings[row_index][c1] not in "+|":
            return False
        if strings[row_index][c2] not in "+|":
            return False
    for col_index in range(c1, c2+1):
        if strings[r1][col_index] not in "+-":
            return False
        if strings[r2][col_index] not in "+-":
            return False

    return True
            
                
