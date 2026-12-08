import math
import string


def cipher_text(plain_text):
    normed = "".join(
        [
            char.lower()
            for char in plain_text
            if (char in string.ascii_letters or char in string.digits)
        ]
    )
    length = len(normed)
    print(length)
    max_value = math.ceil(math.sqrt(length))
    print(max_value)
    if max_value**2 == length:
        columns = max_value
        rows = max_value
    else:
        for i in range(max_value):
            if (i + 1) * (i + 1) > length:
                rows = i + 1
                columns = rows
                break
            elif (i + 1) * (i + 2) > length:
                rows = i + 1
                columns = rows + 1
                break
    print(rows, columns)
    res = ""

    for col in range(columns):
        for row in range(rows):
            index = row * columns + col
            if index >= length:
                res += " "
            else:
                res += normed[index]
        if col < columns - 1:
            res += " "
    return res
