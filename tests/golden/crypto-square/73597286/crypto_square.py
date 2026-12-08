
import math
import re

def cipher_text(plain_text):
    # Step 1: Normalize the text
    normalized = re.sub(r'[^a-z0-9]', '', plain_text.lower())

    # Step 2: Handle empty input
    if not normalized:
        return ""

    # Step 3: Calculate rows and columns
    length = len(normalized)

    rows = math.floor(math.sqrt(length))
    columns = math.ceil(math.sqrt(length))

    if rows * columns < length:
        rows += 1

    if columns < rows:
        columns = rows

    # Step 4: Divide text into rows
    rectangle = [
        normalized[i:i + columns]
        for i in range(0, length, columns)
    ]

    # Step 5: Read columns from top to bottom
    ciphertext = ""

    for col in range(columns):
        for row in range(rows):
            if col < len(rectangle[row]):
                ciphertext += rectangle[row][col]
            else:
                ciphertext += " "

        if col != columns - 1:
            ciphertext += " "

    return ciphertext
