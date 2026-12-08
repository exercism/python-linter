def resistor_label(colors):
    encode = ["black", "brown", "red", "orange", "yellow",
              "green", "blue", "violet", "grey", "white"]
    tolerance_band = {"grey": 0.05, "violet": 0.1, "blue": 0.25, "green": 0.5,
                        "brown": 1, "red": 2, "gold": 5, "silver": 10}
    if len(colors) == 1:
        return "0 ohms"
    if len(colors) == 4:
        code = encode.index(colors[0]) * 10 + encode.index(colors[1])
        zeroes = encode.index(colors[2])
    elif len(colors) == 5:
        code = encode.index(colors[0]) * 100 + encode.index(colors[1]) * 10 + encode.index(colors[2])
        zeroes = encode.index(colors[3])

    tolerance = tolerance_band[colors[-1]]
    value = code * (10 ** zeroes)
    prefixes = ["ohms", "kiloohms", "megaohms", "gigaohms"]
    prefix_index = 0
    while value >= 1000 and prefix_index < 3:
        value /= 1000
        prefix_index += 1
    return f"{value:g} {prefixes[prefix_index]} ±{tolerance}%"
