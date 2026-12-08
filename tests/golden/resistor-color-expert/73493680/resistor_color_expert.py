colorbands = ["black", "brown", "red", "orange", "yellow", "green", "blue", "violet", "grey", "white"]
def resistor_label(colors):
    if len(colors) == 1:
        return "0 ohms"
    if len(colors) == 4:
        base = colors[0:2]
        multiplier = colorbands.index(colors[2])
        tolerance = colors[3]
    if len(colors) == 5:
        base = colors[0:3]
        multiplier = colorbands.index(colors[3])
        tolerance = colors[4]
    result = ""
    for color in base:
        result += str(colorbands.index(color))
    number = int(result) * 10 ** multiplier
    things = ["ohms", "kiloohms", "megaohms"]
    thingcounter = 0
    while number % 1000 == 0 and number > 1000 and thingcounter < 3:
        number //= 1000
        thingcounter += 1
    if number >= 1000 and thingcounter < 3:
        number /= 1000
        thingcounter += 1
    if number == 1.0:
        number = int(number)
    if tolerance == "grey":
        skibidi = "±0.05%"
    elif tolerance == "violet":
        skibidi = "±0.1%"
    elif tolerance == "blue":
        skibidi = "±0.25%"
    elif tolerance == "green":
        skibidi = "±0.5%"
    elif tolerance == "brown":
        skibidi = "±1%"
    elif tolerance == "red":
        skibidi = "±2%"
    elif tolerance == "gold":
        skibidi = "±5%"
    elif tolerance == "silver":
        skibidi = "±10%"
    return f"{number} {things[thingcounter]} " + skibidi
