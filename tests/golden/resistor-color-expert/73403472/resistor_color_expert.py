def get_tolerance_value(resistor_color):
    match resistor_color:
        case "grey":
            return " ±0.05%"
        case "violet":
            return " ±0.1%"
        case "blue":
            return " ±0.25%"
        case "green":
            return " ±0.5%"
        case "brown":
            return " ±1%"
        case "red":
            return " ±2%"
        case "gold":
            return " ±5%"
        case "silver":
            return " ±10%"

def ohm_reading_processor(value):
    if value == 0:
        return f"{value} ohms"
    elif (value / 1000000000 >= 1):
        return f"{value/1000000000} gigaohms"
    elif (value / 1000000 >= 1):
        return f"{value/1000000} megaohms"
    elif (value / 1000 >= 1):
        if value % 1000 == 0:
            return f"{value//1000} kiloohms"        
        return f"{value/1000} kiloohms"
    else:
        return f"{value} ohms"

def ohm_unit_calculator(int_value):
    return 10**int_value

def get_resistor_value(resistor_colors):
    band_value = {
        "black": 0,
        "brown": 1,
        "red": 2,
        "orange": 3,
        "yellow": 4,
        "green": 5,
        "blue": 6,
        "violet": 7,
        "grey": 8,
        "white": 9
    }
    ohm_value = []
    for color in resistor_colors:
        if color in band_value:
            ohm_value.append(band_value[color])
    return ohm_value
        
def resistor_label(colors):
    if len(colors) == 1:
        return "0 ohms"
    elif len(colors) == 4:
        ohm_value = get_resistor_value(colors[:3])
        ohm_unit = ohm_unit_calculator(ohm_value[2])
        ohm_reading = (ohm_value[0]*10 + ohm_value[1]) * ohm_unit
        tolerance_value = get_tolerance_value(colors[3])
    elif len(colors) == 5:
        ohm_value = get_resistor_value(colors[:4])
        ohm_unit = ohm_unit_calculator(ohm_value[3])
        ohm_reading = (ohm_value[0]*100 + ohm_value[1]*10 + ohm_value[2]) * ohm_unit
        tolerance_value = get_tolerance_value(colors[4])

    ohm_output = ohm_reading_processor(ohm_reading) + tolerance_value
    return ohm_output