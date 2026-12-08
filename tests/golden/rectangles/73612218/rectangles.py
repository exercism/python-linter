"""Count rectangles in an ASCII diagram."""


def rectangles(strings):
    """Return the number of rectangles formed by valid ASCII borders."""
    rectangle_count = 0

    for top in range(len(strings)):
        for bottom in range(top + 1, len(strings)):
            for left in range(len(strings[0])):
                if strings[top][left] != "+" or strings[bottom][left] != "+":
                    continue

                for right in range(left + 1, len(strings[0])):
                    if strings[top][right] != "+" or strings[bottom][right] != "+":
                        continue

                    top_edge = all(
                        character in "+-"
                        for character in strings[top][left : right + 1]
                    )
                    bottom_edge = all(
                        character in "+-"
                        for character in strings[bottom][left : right + 1]
                    )
                    left_edge = all(
                        strings[row][left] in "+|"
                        for row in range(top, bottom + 1)
                    )
                    right_edge = all(
                        strings[row][right] in "+|"
                        for row in range(top, bottom + 1)
                    )

                    if top_edge and bottom_edge and left_edge and right_edge:
                        rectangle_count += 1

    return rectangle_count