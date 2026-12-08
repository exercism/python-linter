""" Resistor Color Expert """
def resistor_label(colors):
    """ Resistor Color Expert """

    codes = {"black": 0, "brown": 1, "red": 2, "orange": 3, "yellow": 4,
            "green": 5, "blue": 6, "violet": 7, "grey": 8, "white": 9}

    tolerance = {"grey": "0.05%", "violet": "0.1%", "blue": "0.25%", "green": "0.5%",
                "brown": "1%", "red": "2%", "gold": "5%", "silver": "10%"}

    if len(colors) == 1:
        return "0 ohms"
    
    if len(colors) == 4:
        first_value = codes[colors[0]] * 10 + codes[colors[1]]
        zeros = 10 ** codes[colors[2]]
        total = first_value * zeros

    if len(colors) == 5:
        first_value = codes[colors[0]] * 100 + codes[colors[1]] * 10 + codes[colors[2]]
        zeros = 10 ** codes[colors[3]]
        total = first_value * zeros

    if total >= 1_000_000_000:
        scaled = total / 1_000_000_000
        unit = "gigaohms"
    elif total >= 1_000_000:
        scaled = total / 1_000_000
        unit = "megaohms"
    elif total >= 1_000:
        scaled = total / 1_000
        unit = "kiloohms"
    else:
        scaled = total
        unit = "ohms"
    return format_number(scaled) + " " + unit + " ±" + tolerance[colors[-1]]

    
def format_number(number):
    if number == int(number):
        return str(int(number))
    return str(number)