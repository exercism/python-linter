
def resistor_label(colors):
    color_codes = ["black", "brown", "red", "orange", "yellow",
                   "green", "blue", "violet", "grey", "white"]

    tolerance_codes = {
        "grey": "±0.05%",
        "violet": "±0.1%",
        "blue": "±0.25%",
        "green": "±0.5%",
        "brown": "±1%",
        "red": "±2%",
        "gold": "±5%",
        "silver": "±10%"
    }

    if len(colors) == 1:
        return "0 ohms"

    if len(colors) == 4:
        first = color_codes.index(colors[0])
        second = color_codes.index(colors[1])
        third = color_codes.index(colors[2])

        main_value = first * 10 + second
        multiplier = 10 ** third

        final_value = main_value * multiplier
        tolerance = tolerance_codes[colors[3]]

    elif len(colors) == 5:
        first = color_codes.index(colors[0])
        second = color_codes.index(colors[1])
        third = color_codes.index(colors[2])
        fourth = color_codes.index(colors[3])

        main_value = first * 100 + second * 10 + third
        multiplier = 10 ** fourth

        final_value = main_value * multiplier
        tolerance = tolerance_codes[colors[4]]

    if final_value >= 1_000_000:
        value_label = f"{final_value / 1_000_000:g} megaohms"
    elif final_value >= 1_000:
        value_label = f"{final_value / 1_000:g} kiloohms"
    else:
        value_label = f"{final_value} ohms"

    return f"{value_label} {tolerance}"
