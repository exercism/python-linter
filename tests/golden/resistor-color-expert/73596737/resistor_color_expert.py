color_names = ["black", "brown", "red", "orange", "yellow",
               "green", "blue", "violet", "grey", "white"]

tolerance = ["grey", "violet", "blue", "green",
             "brown", "red", "gold", "silver"]

tolerance_values = ["0.05%", "0.1%", "0.25%", "0.5%",
                    "1%", "2%", "5%", "10%"]


def resistor_label(colors):

    if len(colors) == 1:
        return "0 ohms"

    if len(colors) == 4:
        first = color_names.index(colors[0])
        second = color_names.index(colors[1])
        multiplier = color_names.index(colors[2])
        tol = tolerance_values[tolerance.index(colors[3])]

        value = (first * 10 + second) * (10 ** multiplier)

    elif len(colors) == 5:
        first = color_names.index(colors[0])
        second = color_names.index(colors[1])
        third = color_names.index(colors[2])
        multiplier = color_names.index(colors[3])
        tol = tolerance_values[tolerance.index(colors[4])]

        value = (first * 100 + second * 10 + third) * (10 ** multiplier)

    if value >= 1000000:
        value /= 1000000
        unit = "megaohms"
    elif value >= 1000:
        value /= 1000
        unit = "kiloohms"
    else:
        unit = "ohms"

    return f"{value:g} {unit} ±{tol}"