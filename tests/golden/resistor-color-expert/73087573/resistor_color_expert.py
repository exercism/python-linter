def resistor_label(colors):
    color_list = [
        "black", "brown", "red", "orange", "yellow",
        "green", "blue", "violet", "grey", "white"
    ]

    tolerance_values = {
        "black": 20,
        "brown": 1,
        "red": 2,
        "orange": 0.05,
        "yellow": 0.02,
        "green": 0.5,
        "blue": 0.25,
        "violet": 0.1,
        "grey": 0.05,
        "white": 0.001,
        "gold": 5,
        "silver": 10
    }

    # One band
    if len(colors) == 1:
        number = color_list.index(colors[0])
        return f"{number} ohms"

    # Two bands
    if len(colors) == 2:
        number = color_list.index(colors[0]) * 10
        number += color_list.index(colors[1])
        return f"{number} ohms"

    # Three bands
    if len(colors) == 3:
        number = color_list.index(colors[0]) * 10
        number += color_list.index(colors[1])
        multiplier = color_list.index(colors[2])
        tolerance = None

    # Four bands
    elif len(colors) == 4:
        number = color_list.index(colors[0]) * 10
        number += color_list.index(colors[1])
        multiplier = color_list.index(colors[2])
        tolerance = tolerance_values[colors[3]]

    # Five bands
    elif len(colors) == 5:
        number = color_list.index(colors[0]) * 100
        number += color_list.index(colors[1]) * 10
        number += color_list.index(colors[2])
        multiplier = color_list.index(colors[3])
        tolerance = tolerance_values[colors[4]]

    result = number * (10 ** multiplier)

    if result >= 1_000_000_000:
        result /= 1_000_000_000
        unit = "gigaohms"
    elif result >= 1_000_000:
        result /= 1_000_000
        unit = "megaohms"
    elif result >= 1_000:
        result /= 1_000
        unit = "kiloohms"
    else:
        unit = "ohms"

    if tolerance is None:
        return f"{result:g} {unit}"

    return f"{result:g} {unit} ±{tolerance:g}%"