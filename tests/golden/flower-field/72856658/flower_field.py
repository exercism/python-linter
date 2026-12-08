"""module"""
def annotate(garden):
    """function"""
    if not all(set(row) == set(" *") or set(row) == set(" ") or set(row) == set("*") or row == "" for row in garden):
        raise ValueError("The board is invalid with current input.")
    if not all([len(row) == len(garden[index + 1]) for index, row in enumerate(garden[:-1])]):
        raise ValueError("The board is invalid with current input.")

    counts = [list(row) for row in garden]
    for index, row in enumerate(counts):
        counts[index] = [0 if char == " " else char for char in row]

    adjacent_checks = (-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)
    for row_index, row in enumerate(counts):
        for col_index, col in enumerate(row):
            if col == "*":
                continue
            for x, y in adjacent_checks:
                row_to_check = row_index + x
                col_to_check = col_index + y
                if 0 <= row_to_check < len(counts) and 0 <= col_to_check < len(row):
                    if counts[row_to_check][col_to_check] == "*":
                        counts[row_index][col_index] += 1

    for index, row in enumerate(counts):
        counts[index] = [str(col) for col in row]
    counts = ["".join(row).replace("0", " ") for row in counts]

    return counts

if __name__ == "__main__":
    print(annotate([" * * ", "  *  ", "  *  ", "     "]))
