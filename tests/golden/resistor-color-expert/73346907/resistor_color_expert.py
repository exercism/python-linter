COLOR_CODES = [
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

COLOR_TOLERANCES_CODES = {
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
    """
    
    """
    if len(colors) == 1:
        return f"{COLOR_CODES.index(colors[0])} ohms"
        
    if len(colors) < 5:
        value = (
            COLOR_CODES.index(colors[0]) * 10 
            + COLOR_CODES.index(colors[1])
        ) * 10 ** COLOR_CODES.index(colors[2])
        value_tolerances = COLOR_TOLERANCES_CODES[colors[3]]
    else:
        value = (
            COLOR_CODES.index(colors[0]) * 100 
            + COLOR_CODES.index(colors[1]) * 10
            + COLOR_CODES.index(colors[2])
        ) * 10 ** COLOR_CODES.index(colors[3])
        value_tolerances = COLOR_TOLERANCES_CODES[colors[4]]

    if value >= 1_000_000_000:
        result = f"{value / 1_000_000_000:g} gigaohms"
    elif value >= 1_000_000:
        result = f"{value / 1_000_000:g} megaohms"
    elif value >= 1_000:
        result = f"{value / 1_000:g} kiloohms"
    else:
        result = f"{value} ohms"
    
    return f"{result} ±{value_tolerances}%"
