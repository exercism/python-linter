def resistor_label(colors):
    COLOR_LIST = [
        "black", "brown", "red", "orange", "yellow",
        "green", "blue", "violet", "grey", "white",
    ]

    TOLERANCE = {
        "grey": "0.05%",
        "violet": "0.1%",
        "blue": "0.25%",
        "green": "0.5%",
        "brown": "1%",
        "red": "2%",
        "gold": "5%",
        "silver": "10%",
    }

    digits_str = ""

    if len(colors) == 1:
        return f"0 ohms"

    for color in colors[:-2]:
        digits_str += str(COLOR_LIST.index(color))

    base_value = int(digits_str)
    zeros = COLOR_LIST.index(colors[-2])
    ohms = base_value * (10 ** zeros)
    tolerance = TOLERANCE[colors[-1]]

    if ohms >= 1_000_000_000:
        return f"{ohms / 1_000_000_000:g} gigaohms ±{tolerance}"
    if ohms >= 1_000_000:
        return f"{ohms / 1_000_000:g} megaohms ±{tolerance}"
    if ohms >= 1_000:
        return f"{ohms / 1_000:g} kiloohms ±{tolerance}"
    else:
        return f"{ohms} ohms ±{tolerance}"










