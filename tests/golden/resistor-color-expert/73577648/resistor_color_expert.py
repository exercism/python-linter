
def resistor_label(colors):
    colors_list = [
        "black", "brown", "red", "orange", "yellow",
        "green", "blue", "violet", "grey", "white"
    ]

    tolerance_values = {
        "grey": "0.05",
        "violet": "0.1",
        "blue": "0.25",
        "green": "0.5",
        "brown": "1",
        "red": "2",
        "gold": "5",
        "silver": "10"
    }

    if len(colors) == 1:
        return "0 ohms"

    elif len(colors) == 4:
        first_digit = colors_list.index(colors[0])
        second_digit = colors_list.index(colors[1])

        main_value = first_digit * 10 + second_digit
        multiplier = 10 ** colors_list.index(colors[2])
        resistance = main_value * multiplier

        tolerance = tolerance_values[colors[3]]

    elif len(colors) == 5:
        first_digit = colors_list.index(colors[0])
        second_digit = colors_list.index(colors[1])
        third_digit = colors_list.index(colors[2])

        main_value = first_digit * 100 + second_digit * 10 + third_digit
        multiplier = 10 ** colors_list.index(colors[3])
        resistance = main_value * multiplier

        tolerance = tolerance_values[colors[4]]

    if resistance >= 1_000_000_000:
        return f"{resistance / 1_000_000_000:g} gigaohms ±{tolerance}%"
    elif resistance >= 1_000_000:
        return f"{resistance / 1_000_000:g} megaohms ±{tolerance}%"
    elif resistance >= 1_000:
        return f"{resistance / 1_000:g} kiloohms ±{tolerance}%"
    else:
        return f"{resistance} ohms ±{tolerance}%"
