def convert(input_grid):
    if len(input_grid) % 4 != 0:
        raise ValueError("Number of input lines is not a multiple of four")
    if any(len(line) % 3 != 0 for line in input_grid):
        raise ValueError("Number of input columns is not a multiple of three")

    # The first three lines of each digit, joined together.
    # The fourth line is always blank.
    digits = {
        " _ | ||_|": "0",
        "     |  |": "1",
        " _  _||_ ": "2",
        " _  _| _|": "3",
        "   |_|  |": "4",
        " _ |_  _|": "5",
        " _ |_ |_|": "6",
        " _   |  |": "7",
        " _ |_||_|": "8",
        " _ |_| _|": "9",
    }

    numbers = []
    for top in range(0, len(input_grid), 4):
        rows = input_grid[top:top + 3]
        numbers.append("".join(
            digits.get("".join(row[left:left + 3] for row in rows), "?")
            for left in range(0, len(rows[0]), 3)
        ))

    return ",".join(numbers)

