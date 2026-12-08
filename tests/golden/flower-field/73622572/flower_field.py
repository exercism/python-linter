def annotate(garden):
    if not garden:
        return []

    rows = len(garden)
    cols = len(garden[0])

    # Validate the garden
    for row in garden:
        if len(row) != cols:
            raise ValueError("The board is invalid with current input.")

        for cell in row:
            if cell not in (" ", "*"):
                raise ValueError("The board is invalid with current input.")

    result = []

    # All 8 possible neighboring directions
    directions = [
        (-1, -1), (-1, 0), (-1, 1),
        (0, -1),           (0, 1),
        (1, -1),  (1, 0),  (1, 1)
    ]

    for r in range(rows):
        new_row = ""

        for c in range(cols):

            # Keep flowers unchanged
            if garden[r][c] == "*":
                new_row += "*"
                continue

            flower_count = 0

            # Check all neighboring cells
            for dr, dc in directions:
                nr = r + dr
                nc = c + dc

                if 0 <= nr < rows and 0 <= nc < cols:
                    if garden[nr][nc] == "*":
                        flower_count += 1

            # Add count or leave empty
            if flower_count > 0:
                new_row += str(flower_count)
            else:
                new_row += " "

        result.append(new_row)

    return result