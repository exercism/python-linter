def annotate(input_board):
    # Function body starts here
    # --------输入校验--------
    # 1. 所有行长度必须相等
    row_length = None
    for row in input_board:
        if row_length is None:
            row_length = len(row)
        else:
            if len(row) != row_length:
                raise ValueError("The board is invalid with current input.")
        # 2. 只能包含 * 和空格
        for ch in row:
            if ch not in ('*', ' '):
                raise ValueError("The board is invalid with current input.")

    rows_total = len(input_board)
    cols_total = row_length
    result = []

    # 8个偏移量：上下左右，4个对角线
    deltas = [(-1, -1), (-1, 0), (-1, 1),
              (0, -1),          (0, 1),
              (1, -1),  (1, 0), (1, 1)]

    for r in range(rows_total):
        new_row_chars = []
        for c in range(cols_total):
            current_char = input_board[r][c]
            if current_char == '*':
                # 花朵直接保留
                new_row_chars.append('*')
            else:
                # 空格：统计周围花数量
                flower_count = 0
                for dr, dc in deltas:
                    nr = r + dr
                    nc = c + dc
                    # 判断坐标不越界
                    if 0 <= nr < rows_total and 0 <= nc < cols_total:
                        if input_board[nr][nc] == '*':
                            flower_count += 1
                if flower_count == 0:
                    new_row_chars.append(' ')
                else:
                    new_row_chars.append(str(flower_count))
        result.append(''.join(new_row_chars))
    return result
