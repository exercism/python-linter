def rectangles(strings: list[str]) -> int:
    if not strings:
        return 0

    rows = len(strings)
    cols = len(strings[0])
    if rows < 2 or cols < 2:
        return 0

    row_plus_cols: dict[int, list[int]] = {}
    for r in range(rows):
        for c in range(len(strings[r])):
            if strings[r][c] == "+":
                row_plus_cols.setdefault(r, []).append(c)

    def has_horiz_edge(r: int, c1: int, c2: int) -> bool:
        return all(strings[r][col] in ("+", "-") for col in range(c1 + 1, c2))

    def has_vert_edge(r1: int, r2: int, c: int) -> bool:
        return all(strings[row][c] in ("+", "|") for row in range(r1 + 1, r2))

    count = 0
    sorted_rows = sorted(row_plus_cols.keys())

    for i, r1 in enumerate(sorted_rows):
        cols_r1 = row_plus_cols[r1]
        for r2 in sorted_rows[i + 1 :]:
            cols_r2_set = set(row_plus_cols[r2])
            common_cols = [c for c in cols_r1 if c in cols_r2_set]

            for idx_c1 in range(len(common_cols)):
                c1 = common_cols[idx_c1]
                for c2 in common_cols[idx_c1 + 1 :]:
                    if (
                        has_horiz_edge(r1, c1, c2)
                        and has_horiz_edge(r2, c1, c2)
                        and has_vert_edge(r1, r2, c1)
                        and has_vert_edge(r1, r2, c2)
                    ):
                        count += 1

    return count