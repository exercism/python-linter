COLORS = [
    "black", "brown", "red", "orange", "yellow",
    "green", "blue", "violet", "grey", "white"
]

COLORS_MAP = {
    color: index for index, color in enumerate(COLORS)
}

TOLERANCE_MAP = {
    "grey": "0.05%",
    "violet": "0.1%",
    "blue": "0.25%",
    "green": "0.5%",
    "brown": "1%",
    "red": "2%",
    "gold": "5%",
    "silver": "10%",
}

def resistor_label(colors):
    if (len(colors) <= 1):
        return f"{COLORS_MAP[colors[0]]} ohms"
    elif (len(colors) <= 2):
        return f"{COLORS_MAP[colors[0]] * 10 + COLORS_MAP[colors[1]]} ohms"
    elif (len(colors) <= 4):
        resistance = (COLORS_MAP[colors[0]] * 10 + COLORS_MAP[colors[1]]) * 10 ** COLORS_MAP[colors[2]]
    elif (len(colors) <= 5):
        resistance = (COLORS_MAP[colors[0]] * 100 + COLORS_MAP[colors[1]] * 10 + COLORS_MAP[colors[2]]) * 10 ** COLORS_MAP[colors[3]]

    if resistance == 0:
        result = "0 ohms"
    elif resistance >= 1_000_000_000:
        result = f"{resistance / 1_000_000_000:g} gigaohms"
    elif resistance >= 1_000_000:
        result =  f"{resistance / 1_000_000:g} megaohms"
    elif resistance >= 1_000:
        result = f"{resistance / 1_000:g} kiloohms"
    else:
        result = f"{resistance} ohms"

    if len(colors) <= 3:
        return f"{result}"

    return f"{result} ±{TOLERANCE_MAP[colors[-1]]}"
