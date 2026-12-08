def rectangles(strings):
    if not strings or not strings[0]:
        return 0

    rows = len(strings)
    cols = len(strings[0])
    count = 0

    for r1 in range(rows):
        for c1 in range(cols):
            if strings[r1][c1] != "+":
                continue
            
            for r2 in range(r1 + 1, rows):
                for c2 in range(c1 + 1, cols):
                    
                    if strings[r1][c2] == "+" and strings[r2][c1] == "+" and strings[r2][c2] == "+":
                        
                        top_bottom_valid = True
                        for c in range(c1 + 1, c2):
                            if strings[r1][c] not in ("-", "+") or strings[r2][c] not in ("-", "+"):
                                top_bottom_valid = False
                                break
                        
                        if not top_bottom_valid:
                            continue
                        
                        left_right_valid = True
                        for r in range(r1 + 1, r2):
                            if strings[r][c1] not in ("|", "+") or strings[r][c2] not in ("|", "+"):
                                left_right_valid = False
                                break
                        
                        if left_right_valid:
                            count += 1

    return count
