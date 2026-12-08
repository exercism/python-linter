"""implement module to evaluate ascii strings for drawn rectangles """

def rectangles(strings: list[str]) -> int:
    """ 
        loop fn to evaluate each row and column and possible corners found.
        all input strings will be equal lengths.
        return the count of rectangles found in the input
    """
    output_count = 0

    zipped_strings = [''.join(char) for char in zip(*strings)]

    for row_index, row in enumerate(strings):
        for column_index, column in enumerate(row):
            if column != '+':
                continue

            top_right = column_index # reset per row change
            while top_right >= 0: #check multiple 2nd corners for each 1st corner

                top_right = find_corner(row, top_right)  #find next rectangle corner
                if top_right == -1:
                    break

                bottom_left = row_index # reset per change in corner 2
                while bottom_left >= 0: 
                
                    #find 3rd rect corner in starting column
                    bottom_left = find_corner(zipped_strings[column_index], bottom_left)
                    if bottom_left == -1:
                        break

                    #confirm 4th rect corner
                    if not check_corner(strings, top_right, bottom_left):
                        continue

                    #check all sides
                    if trace_rectangle(strings, zipped_strings, row_index, column_index, bottom_left, top_right):
                        output_count += 1

    return output_count

def find_corner(string: str, first: int) -> int:
    """fn to find the next '+' in string after first position """
    return string.find('+',first+1)

def check_corner(strings: list[str], second: int, third: int) -> bool:
    """fn to confirm a rectangle corner exists at specific row&column coordinate """
    char = strings[third][second]
    return char == '+'

def check_side(string: str, start: int, end: int, match_char: str) -> bool:
    """boolean test to confirm chars present in rectangle side for either horizontal or vertical sides """
    return all(char == match_char or char == '+' for char in string[start+1:end])

def trace_rectangle(strings: list[str], zipped_strings: list[str], top_row: int, left_col: int, bottom_row: int, right_col: int) -> bool:
    """boolean test to confirm all 4 sides of rectangle are complete """
    if not check_side(zipped_strings[left_col], top_row, bottom_row, '|'):
        return False
    if not check_side(zipped_strings[right_col], top_row, bottom_row, '|'):
        return False
    if not check_side(strings[top_row], left_col, right_col, '-'):
        return False
    if not check_side(strings[bottom_row], left_col, right_col, '-'):
        return False
    return True