
import math


def normalize(plain_text):
    return ''.join(
        char.lower()
        for char in plain_text
        if char.isalnum()
    )


def cipher_text(plain_text):
    normalized = normalize(plain_text)

    if not normalized:
        return ""

    length = len(normalized)

    rows = math.floor(math.sqrt(length))
    columns = math.ceil(math.sqrt(length))

    if rows * columns < length:
        rows += 1

    if columns < rows:
        columns = rows

    rectangle = [
        normalized[i:i + columns]
        for i in range(0, length, columns)
    ]

    result = []

    for col in range(columns):
        chunk = ''.join(
            row[col] if col < len(row) else ' '
            for row in rectangle
        )
        result.append(chunk)

    return ' '.join(result)


def encode(plain_text):
    return cipher_text(plain_text)
