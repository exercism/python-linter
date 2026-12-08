"""Module containing a function to count the number of rectangles in an ASCII diagram."""


def rectangles(diagram: list[str]) -> int:
    """Return the number of rectangles in an ASCII diagram."""
    rectangle_num = 0
    for row, row_contents in enumerate(diagram):
        for col, codepoint in enumerate(row_contents):
            if codepoint != "+":
                continue

            # get the column numbers of all possible corners
            corner_cols: list[int] = []
            for corner_col in range(col + 1, len(row_contents)):
                if row_contents[corner_col] == "+":
                    corner_cols.append(corner_col)
                elif row_contents[corner_col] != "-":
                    break

            for corner_col in corner_cols:
                for corner_row in range(row + 1, len(diagram)):
                    # check if left side is valid
                    if diagram[corner_row][col] not in "|+":
                        break
                    elif diagram[corner_row][corner_col] == "+":
                        # check if bottom-left corner and bottom side is valid
                        if diagram[corner_row][col] == "+" and all(
                            diagram[corner_row][check_col] in "-+"
                            for check_col in range(col + 1, corner_col)
                        ):
                            rectangle_num += 1
                    elif diagram[corner_row][corner_col] != "|":
                        break

    return rectangle_num
