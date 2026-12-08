def label(colors, mulitplier):
    all_colors = ["black", "brown", "red", "orange", "yellow", "green", "blue", "violet", "grey", "white"]
    if len(colors) == 2:
        value = all_colors.index(colors[0]) * 10 + all_colors.index(colors[1])
    else:
        value = all_colors.index(colors[0]) * 100 + all_colors.index(colors[1]) * 10 + all_colors.index(colors[2])
    value *= 10 ** all_colors.index(mulitplier)
    if value < 10 ** 3:
        return str(value) + " ohms"
    if value >= 10 ** 9:
        value = value / (10 ** 9)
        suf = " gigaohms"
    elif value >= 10 ** 6:
        value = value / (10 ** 6)
        suf = " megaohms"
    elif value >= 10 ** 3:
        value = value / (10 ** 3)
        suf = " kiloohms"
    else:
        pass
    if value % 1 == 0:
        value = int(value)
    return str(value) + suf


def resistor_label(colors):
    all_tolerance = {"grey":0.05,
                    "violet":0.1,
                    "blue":0.25,
                    "green":0.5,
                    "brown":1,
                    "red":2,
                    "gold":5,
                    "silver":10}
    if len(colors) == 1:
        return "0 ohms"
    label_colors = label(colors[:-2], colors[-2])
    if label_colors == "0 ohms":
        return label_colors
    else:
        return label_colors + " ±" + str(all_tolerance[colors[-1]]) + "%"
    
