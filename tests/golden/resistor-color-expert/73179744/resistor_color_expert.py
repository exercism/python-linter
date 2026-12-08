COLORS = [
    "black",
    "brown",
    "red",
    "orange",
    "yellow",
    "green",
    "blue",
    "violet",
    "grey",
    "white"
]

TOLERANCES = {
    "grey": 0.05,
    "violet": 0.1,
    "blue": 0.25,
    "green": 0.5,
    "brown": 1,
    "red": 2,
    "gold": 5,
    "silver": 10
}

def resistor_label(colors):
    if len(colors) == 1:
        return "0 ohms"

    if len(colors) == 4:
        first = COLORS.index(colors[0])
        second = COLORS.index(colors[1])
        multiplier = COLORS.index(colors[2])
        tolerance = TOLERANCES[colors[-1]]

        value = (first * 10) + second
        value = value * (10 ** multiplier)
    
    elif len(colors) == 5:
        first = COLORS.index(colors[0])
        second = COLORS.index(colors[1])
        third = COLORS.index(colors[2])
        multiplier = COLORS.index(colors[3])
        tolerance = TOLERANCES[colors[-1]]

        value = (first * 100) + (second * 10) + third
        value = value * (10 ** multiplier)

    if value >= 1_000_000_000:
        value = value / 1_000_000_000
        unit = "gigaohms"
    elif value >= 1_000_000:
        value = value / 1_000_000
        unit = "megaohms"
    elif value >= 1_000:
        value = value / 1_000
        unit = "kiloohms"
    else:
        unit = "ohms"

    if isinstance(value, float) and value.is_integer():
        value = int(value )

    return str(value) + " " + unit + " ±" + str(tolerance) + "%"
