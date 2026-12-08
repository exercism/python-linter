def transpose(text):
    row_count = text.count("\n")+1
    col_len = 0
    for row in text.split("\n"):
        if len(row) > col_len:
            col_len = len(row)
    result = ""
    for col in range(col_len):
        line = ""
        for row in text.split("\n"):
            character = "&" if len(row) <= col else row[col]
            line += character
        line = line.rstrip("&").replace("&"," ")
        result += line
        result += "\n" if col < col_len -1 else ""
    return result