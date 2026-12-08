def label(colors):
    final = ""
    i = 0

    if colors[0] == "black" and colors[1] == "black" and colors[2] == "black":
        return f"0 ohms"

    if len(colors) > 3:
        colors = colors[0:3]

    while i < len(colors)-1:
        if i == 0 and colors[i] == "black":
            i += 1
            continue
        else:
            if colors[i] == "black":
                final += "0"
            elif colors[i] == "brown":
                final += "1"
            elif colors[i] == "red":
                final += "2"
            elif colors[i] == "orange":
                final += "3"
            elif colors[i] == "yellow":
                final += "4"
            elif colors[i] == "green":
                final += "5"
            elif colors[i] == "blue":
                final += "6"
            elif colors[i] == "violet":
                final += "7"
            elif colors[i] == "grey":
                final += "8"
            elif colors[i] == "white":
                final += "9"
        i += 1

    if colors[2] == "black":
        final = int(final) * 10 ** 0
    elif colors[2] == "brown":
        final = int(final) * 10 ** 1
    elif colors[2] == "red":
        final = int(final) * 10 ** 2
    elif colors[2] == "orange":
        final = int(final) * 10 ** 3
    elif colors[2] == "yellow":
        final = int(final) * 10 ** 4
    elif colors[2] == "green":
        final = int(final) * 10 ** 5
    elif colors[2] == "blue":
        final = int(final) * 10 ** 6
    elif colors[2] == "violet":
        final = int(final) * 10 ** 7
    elif colors[2] == "grey":
        final = int(final) * 10 ** 8
    elif colors[2] == "white":
        final = int(final) * 10 ** 9

    value = int(final)

    if value < 1_000:
        return f"{value} ohms"
    elif value < 1_000_000:
        return f"{value // 1_000} kiloohms"
    elif value < 1_000_000_000:
        return f"{value // 1_000_000} megaohms"
    else:
        return f"{value // 1_000_000_000} gigaohms"
