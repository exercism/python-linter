def cipher_text(plain_text):
    pass
import math


def cipher_text(plain_text):
    normalized = "".join(
        ch.lower()
        for ch in plain_text
        if ch.isalnum()
    )

    if not normalized:
        return ""

    length = len(normalized)

    c = math.ceil(math.sqrt(length))
    r = math.ceil(length / c)

    rows = [
        normalized[i:i + c]
        for i in range(0, length, c)
    ]

    rows = [row.ljust(c) for row in rows]

    columns = []

    for col in range(c):
        columns.append(
            "".join(row[col] for row in rows)
        )

    return " ".join(columns)