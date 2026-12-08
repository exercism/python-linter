"""Compute the next generation in Conway's Game of Life."""


def tick(board):
    """Return the next board state without modifying the input."""
    next_board = []

    for row_index, row in enumerate(board):
        next_row = []

        for column_index, cell in enumerate(row):
            live_neighbors = 0

            for row_offset in (-1, 0, 1):
                for column_offset in (-1, 0, 1):
                    if row_offset == 0 and column_offset == 0:
                        continue

                    neighbor_row = row_index + row_offset
                    neighbor_column = column_index + column_offset

                    if (
                        0 <= neighbor_row < len(board)
                        and 0 <= neighbor_column < len(board[neighbor_row])
                    ):
                        live_neighbors += (
                            board[neighbor_row][neighbor_column] == 1
                        )

            is_alive = cell == 1
            next_row.append(
                int(
                    (is_alive and live_neighbors in (2, 3))
                    or (not is_alive and live_neighbors == 3)
                )
            )

        next_board.append(next_row)

    return next_board