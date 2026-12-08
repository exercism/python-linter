
digit_map = {
    "     |  |": "1",
    " _  _||_ ": "2",
    " _  _| _|": "3",
    "   |_|  |": "4",
    " _ |_  _|": "5",
    " _ |_ |_|": "6",
    " _   |  |": "7",
    " _ |_||_|": "8",
    " _ |_| _|": "9",
    " _ | ||_|": "0",
}


def convert(input_grid):
    size = len(input_grid)

    if size % 4 != 0:
        raise ValueError("Number of input lines is not a multiple of four")

    layer_size = size // 4
    out = ""
    for i in range(layer_size):
        section = input_grid[0+(i*4):4+(i*4)]
        section_size = len(section[0])
        if section_size % 3 != 0:
            raise ValueError("Number of input columns is not a multiple of three")

        row_size = section_size // 3
        for i in range(row_size):
            top = section[0][0+(i*3):3+(i*3)]
            middle = section[1][0+(i*3):3+(i*3)]
            bottom = section[2][0+(i*3):3+(i*3)]
            word = top + middle + bottom

            if word in digit_map:
                x = digit_map[word]
            else:
                x = "?"
            out += x
        out += ","
    return out[:-1]

