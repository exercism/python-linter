# checks: too-many-nested-blocks
"""Deeply nested blocks."""


def search(grid, wanted):
    for row in grid:  # [too-many-nested-blocks]
        for cell in row:
            if cell:
                while cell:
                    try:
                        if cell == wanted:
                            return cell
                    except ValueError:
                        pass
                    cell = cell[1:]
    return None


def shallow(grid):
    for row in grid:
        for cell in row:
            if cell:
                if cell > 1:
                    print(cell)
                elif cell > 2:
                    print(cell)
                elif cell > 3:
                    print(cell)
                elif cell > 4:
                    print(cell)
    return grid


def reset_by_with(grid):
    for row in grid:
        for cell in row:
            if cell:
                with open(cell, encoding="utf-8") as handle:
                    for line in handle:
                        if line:
                            print(line)
    return grid
