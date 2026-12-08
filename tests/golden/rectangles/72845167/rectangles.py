"""implement module to evaluate ascii strings for drawn rectangles """

def rectangles(strings):
    """ loop fn to evaluate each row and column and possible corners found """
    output_count = 0

    zipped_strings = ["".join(char) for char in zip(*strings)]

    for row_index, row in enumerate(strings):
        for column_index, column in enumerate(row):
            if column == '+':  

                corner_two = column_index # reset per row change
                while corner_two >= 0: #check multiple 2nd corners for each 1st corner

                    #find next rectangle corner
                    corner_two = find_corner(row, corner_two)
                    if corner_two == -1:
                        break

                    corner_three = row_index # reset per change in corner 2
                    while corner_three >= 0: 
                   
                        #find 3rd rect corner in starting column
                        corner_three = find_corner(zipped_strings[column_index], corner_three)
                        if corner_three == -1:
                            break

                        #confirm 4th rect corner
                        corner_four = check_corner(strings, corner_two, corner_three)
                        if not corner_four:
                            continue

                        #check all sides
                        check_sides = trace_rectangle(strings, zipped_strings, row_index, column_index, corner_three, corner_two)
                        
                        if corner_four and check_sides:
                            output_count += 1


    return output_count

def find_corner(string: str, first: int) -> int:
    """fn to find the next '+' in string after first position """
    return string.find('+',first+1)

def check_corner(strings: list[str], second: int, third: int) -> bool:
    char = strings[third][second]
    return char == '+'

def check_side(string: str, start: int, end: int, match_char: str) -> bool:
    #side_chars = string[start+1:end]
    return all(char == match_char or char == '+' for char in string[start+1:end])

def trace_rectangle(strings: list[str], zipped_strings: list[str], top_row: int, left_col: int, bottom_row: int, right_col: int) -> bool:
    if not check_side(zipped_strings[left_col], top_row, bottom_row, '|'):
        return False
    if not check_side(zipped_strings[right_col], top_row, bottom_row, '|'):
        return False
    if not check_side(strings[top_row], left_col, right_col, '-'):
        return False
    if not check_side(strings[bottom_row], left_col, right_col, '-'):
        return False
    return True
