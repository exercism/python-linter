def transpose(text: str) -> str:
    if not text:
        return ""

    lines = text.split("\n")
    num_lines = len(lines)

    # For each row i, find the longest line appearing after index i.
    # Padding shorter lines only to max_following[i] preserves interior
    # spaces needed by longer later lines without adding trailing spaces.
    max_following = [0] * num_lines
    longest_so_far = 0
    for i in range(num_lines - 1, -1, -1):
        max_following[i] = longest_so_far
        if len(lines[i]) > longest_so_far:
            longest_so_far = len(lines[i])

    padded_lines = [
        lines[i].ljust(max(len(lines[i]), max_following[i]))
        for i in range(num_lines)
    ]

    max_cols = max(len(line) for line in padded_lines)
    columns = [
        "".join(line[col] for line in padded_lines if col < len(line))
        for col in range(max_cols)
    ]

    return "\n".join(columns)