COLORS = [
    "black", "brown", "red", "orange", "yellow",
    "green", "blue", "violet", "grey", "white",
]

TOLERANCE = {
    "grey":0.05,
    "violet": 0.1,
    "blue": 0.25,
    "green": 0.5,
    "brown": 1,
    "red": 2,
    "gold": 5,
    "silver": 10,
}

UNITS = [(10**9, "gigaohms"), (10**6, "megaohms"), (10**3, "kiloohms"), (1, "ohms")]




def resistor_label(colors):
    if len(colors) == 1:
        return f"0 ohms"

    res = ""
    
    for color in colors[:-2]:
        res += str(COLORS.index(color))
    value = int(res) * 10 ** COLORS.index(colors[-2])
    tolerance = TOLERANCE[colors[-1]]

    for divisor, name in UNITS:
        if value >= divisor:
            return f"{value / divisor:g} {name} ±{tolerance}%"

            

    
        
