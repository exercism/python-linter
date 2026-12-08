def tolerance(color):
    return {
        "brown": "±1%",
        "red": "±2%",
        "green": "±0.5%",
        "blue": "±0.25%",
        "violet": "±0.1%",
        "grey": "±0.05%",
        "gold": "±5%",
        "silver": "±10%",
    }.get(color, "")


def resistor_label(bands):
    if len(bands) == 4:
        color_1, color_2, zeroes, tolerance_color = bands
        main_value = color_code(color_1) * 10 + color_code(color_2)
    elif len(bands) == 5:
        color_1, color_2, color_3, zeroes, tolerance_color = bands
        main_value = color_code(color_1) * 100 + color_code(color_2) * 10 + color_code(color_3)
    elif len(bands) == 1:
        color_1 = bands[0]
        main_value = color_code(color_1)
        tolerance_color, zeroes = [None, "black"]
    
    tolerance_value = tolerance(tolerance_color)
    multiplier = 10 ** color_code(zeroes)
    resistance = main_value * multiplier
    metric_prefix = ""

    if 10 ** 3 <= resistance < 10 ** 6:
        metric_prefix = "kilo"
        resistance /= 10 ** 3
    elif 10 ** 6 <= resistance < 10 ** 9:
        metric_prefix = "mega"
        resistance /= 10 ** 6
    elif 10 ** 9 <= resistance:
        metric_prefix = "giga"
        resistance /= 10 ** 9

    if resistance == int(resistance):
        resistance = int(resistance)
    return f"{resistance} {metric_prefix}ohms {tolerance_value}".strip()

def color_code(color):
    return colors().index(color)

def colors():
    return [
        "black",
        "brown",
        "red",
        "orange",
        "yellow",
        "green",
        "blue",
        "violet",
        "grey",
        "white",
    ]