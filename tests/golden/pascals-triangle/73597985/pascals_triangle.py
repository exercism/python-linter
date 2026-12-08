def rows(row_count):
    pass

def rows(row_count):
    # Raise an error for negative row counts
    if row_count < 0:
        raise ValueError("number of rows is negative")

    # Base case
    if row_count == 0:
        return []

    if row_count == 1:
        return [[1]]

    # Recursive call to get previous rows
    triangle = rows(row_count - 1)

    # Generate the next row
    previous_row = triangle[-1]
    new_row = [1]

    for i in range(len(previous_row) - 1):
        new_row.append(previous_row[i] + previous_row[i + 1])

    new_row.append(1)

    triangle.append(new_row)

    return triangle
