"""Encode text using a square code."""


def cipher_text(plain_text):
    """Normalize and encode text in square-code chunks."""
    normalized = "".join(
        character
        for character in plain_text.lower()
        if character.isalnum()
    )

    if not normalized:
        return ""

    columns = 1
    while columns * columns < len(normalized):
        columns += 1

    rows_count = (len(normalized) + columns - 1) // columns
    rows = [
        normalized[start : start + columns].ljust(columns)
        for start in range(0, len(normalized), columns)
    ]

    return " ".join(
        "".join(row[column] for row in rows)
        for column in range(columns)
    )