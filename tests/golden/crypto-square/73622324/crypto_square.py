
import math
import re


def cipher_text(plain_text):
    # Step 1: Normalize the text
    normalized = re.sub(r"[^a-z0-9]", "", plain_text.lower())

    if not normalized:
        return ""

    # Step 2: Calculate rows and columns
    length = len(normalized)
    cols = math.ceil(math.sqrt(length))
    rows = math.ceil(length / cols)

    # Step 3: Divide the text into rows
    rectangle = [
        normalized[i:i + cols]
        for i in range(0, length, cols)
    ]

    # Step 4: Read characters column by column
    result = []

    for col in range(cols):
        chunk = ""

        for row in rectangle:
            if col < len(row):
                chunk += row[col]
            else:
                chunk += " "

        result.append(chunk)

    # Step 5: Join chunks with spaces
    return " ".join(result)
