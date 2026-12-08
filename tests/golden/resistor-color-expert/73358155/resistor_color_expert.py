def resistor_label(colors):
    color_band = {
        "black": 0,
        "brown": 1,
        "red": 2,
        "orange": 3,
        "yellow": 4,
        "green": 5,
        "blue": 6,
        "violet": 7,
        "grey": 8,
        "white": 9
    }

    tolerance_color = {  # last band color
        "grey": 0.05,
        "violet": 0.1,
        "blue": 0.25,
        "green": 0.5,
        "brown": 1,
        "red": 2,
        "gold": 5,
        "silver": 10
    }

    final = None
    value = None
    if len(colors) == 4:
        value_1, value_2, multiplier, tolerance = colors
        final = str(color_band[value_1]) + str(color_band[value_2]) + "0"*color_band[multiplier]
    if len(colors) == 5:
        value_1, value_2, value_3, multiplier, tolerance = colors
        final = str(color_band[value_1]) + str(color_band[value_2]) + str(color_band[value_3]) + "0"*color_band[multiplier]
    if len(colors) == 1:
        return f"{str(color_band[colors[0]])} ohms"

    if int(final) == 0:
        value = "0 ohms"

    if (int(final) / 1000000000) >= 1:
        value = f"{int(final) / 1000000000:g} gigaohms"
    elif (int(final) / 1000000) >= 1:
        value = f"{int(final) / 1000000:g} megaohms"
    elif (int(final) / 1000) >= 1:
        value = f"{int(final) / 1000:g} kiloohms"
    else:
        value = final + " ohms"

    return f"{value} ±{tolerance_color[tolerance]}%"