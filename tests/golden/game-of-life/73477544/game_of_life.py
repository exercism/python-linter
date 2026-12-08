SHIFTS = [(-1, -1), (0, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (0, 1), (1, 1)]


def tick(matrix: list[list[int]]) -> list[list[int]]:
    if not matrix:
        return []

    borns = []
    dieds = []
    rows = len(matrix)
    cols = len(matrix[0])

    for y in range(rows):
        for x in range(cols):
            cell = matrix[y][x]
            num_live = _calc_num_live_neighbors(matrix, x, y, cols, rows)
            if cell == 1 and num_live in (2, 3):
                continue
            elif cell == 0 and num_live == 3:
                borns.append((x, y))
            else:
                dieds.append((x, y))

    result = [row[:] for row in matrix]
    for x, y in borns:
        result[y][x] = 1
    for x, y in dieds:
        result[y][x] = 0

    return result


def _calc_num_live_neighbors(matrix: list[list[int]], x, y, cols, rows) -> int:
    num_live = 0
    for shift in SHIFTS:
        xn = x + shift[0]
        yn = y + shift[1]
        if 0 <= xn < cols and 0 <= yn < rows and matrix[yn][xn]:
            num_live += 1
    return num_live

