
DIGITS = {
    (" _ ",
     "| |",
     "|_|",
     "   "): "0",

    ("   ",
     "  |",
     "  |",
     "   "): "1",

    (" _ ",
     " _|",
     "|_ ",
     "   "): "2",

    (" _ ",
     " _|",
     " _|",
     "   "): "3",

    ("   ",
     "|_|",
     "  |",
     "   "): "4",

    (" _ ",
     "|_ ",
     " _|",
     "   "): "5",

    (" _ ",
     "|_ ",
     "|_|",
     "   "): "6",

    (" _ ",
     "  |",
     "  |",
     "   "): "7",

    (" _ ",
     "|_|",
     "|_|",
     "   "): "8",

    (" _ ",
     "|_|",
     " _|",
     "   "): "9"
}


def convert(input_grid):
    if len(input_grid) % 4 != 0:
        raise ValueError("Number of input lines is not a multiple of four")

    if any(len(line) % 3 != 0 for line in input_grid):
        raise ValueError("Number of input columns is not a multiple of three")

    if len(set(map(len, input_grid))) > 1:
        raise ValueError("Input lines must have the same length")

    result = []

    for row_start in range(0, len(input_grid), 4):
        rows = input_grid[row_start:row_start + 4]
        digits = ""

        for col_start in range(0, len(rows[0]), 3):
            cell = tuple(
                row[col_start:col_start + 3]
                for row in rows
            )

            digits += DIGITS.get(cell, "?")

        result.append(digits)

    return ",".join(result)
