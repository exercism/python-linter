COLORS = ["black", "brown", "red", "orange", "yellow", "green", "blue", "violet", "grey", "white"]
TOLERANCE = {
    "grey": "0.05%",
    "violet": "0.1%",
    "blue": "0.25%",
    "green": "0.5%",
    "brown": "1%",
    "red": "2%",
    "gold": "5%",
    "silver": "10%"
}

def resistor_label(colors):
    if len(colors) == 1:
        return "0 ohms"

    value_str = ""
    if len(colors) == 4:
        value = (COLORS.index(colors[0]) * 10 + COLORS.index(colors[1])) * 10 ** COLORS.index(colors[2])
        tolerance_str = TOLERANCE[colors[3]]
    elif len(colors) == 5:
        value = (COLORS.index(colors[0]) * 100 + COLORS.index(colors[1]) * 10 + COLORS.index(colors[2])) * 10 ** COLORS.index(colors[3])
        tolerance_str = TOLERANCE[colors[4]]
        
    if value >= 1000000000:
        value_str = f"{value / 1000000000:g} gigaohms"
    elif value >= 1000000:
        value_str = f"{value / 1000000:g} megaohms"
    elif value >= 1000:
        value_str = f"{value / 1000:g} kiloohms"
    else: 
        value_str = str(value) + " ohms"

    return value_str + " ±" + tolerance_str

        
        
