c10 = {
        "black": "0",
        "brown": "1",
        "red": "2",
        "orange": "3",
        "yellow": "4",
        "green": "5",
        "blue": "6",
        "violet": "7",
        "grey": "8",
        "white": "9",
    }

ctol = {
    "grey": " ±0.05%",
    "violet": " ±0.1%",
    "blue": " ±0.25%",
    "green": " ±0.5%",
    "brown": " ±1%",
    "red": " ±2%",
    "gold": " ±5%",
    "silver": " ±10%",
}

def format_ohms(value):
    units = ["ohms", "kiloohms", "megaohms", "gigaohms"]
    unit_index = 0
    
    # Keep dividing by 1000 as long as the number is 1000 or greater
    while value >= 1000 and unit_index < len(units) - 1:
        value /= 1000
        unit_index += 1
        
    # :g removes unnecessary trailing '.0' (e.g., 2.0 becomes 2, while 2.5 stays 2.5)
    return f"{value:g} {units[unit_index]}"

def resistor_label(colors):
    if len(colors)==1 and colors[0]=="black":
        return "0 ohms"
    if len(colors)==4:
        exponent_index = 2
    if len(colors)==5:
        exponent_index = 3
    digits = ""
    for color in colors[0:exponent_index]:
        digits += c10[color]
    nr_zeros = int(c10[colors[exponent_index]])
    digits += "0" * nr_zeros
    label = format_ohms(int(digits))
    label = label + ctol[colors[-1]]
    return label
    
