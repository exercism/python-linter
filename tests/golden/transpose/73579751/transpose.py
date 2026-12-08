def transpose(text):
    if not text:
        return ""

    lines = text.split("\n")
    max_len = 0
    for line in lines:
        if len(line) > max_len:
            max_len = len(line)

    padded = []
    for line in lines:
        chars = []
        for char in line:
            chars.append(char)
        for idx in range(max_len - len(line)):
            chars.append(None)
        padded.append(chars)

    rows = []
    for col in zip(*padded):
        row = []
        for char in col:
            row.append(char)
        while row and row[-1] is None:
            row.pop()

        row_text = ""
        for char in row:
            if char is None:
                row_text += " "
            else:
                row_text += char
        rows.append(row_text)

    return "\n".join(rows)
