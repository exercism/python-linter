BASE10 = 10

COLOR_VALUES = {
    "black": 0,
    "brown": 1,
    "red": 2,
    "orange": 3,
    "yellow": 4,
    "green": 5,
    "blue": 6,
    "violet": 7,
    "grey": 8,
    "white": 9,
}
def label(colors):
    base = []
    for value in colors[:2]:
        base.append(str(COLOR_VALUES[value]))
    multiplier = (BASE10 ** (COLOR_VALUES[colors[2]]))
    base.append(str(multiplier)[1:])
    base = int("".join(base))
    if base >= 1e9:
        unit = "gigaohms"
        base = int(base/1e9)
    elif base >= 1e6:
        unit = "megaohms"
        base = int(base/1e6)
    elif base >= 1e3:
        unit = "kiloohms"
        base = int(base/1e3)    
    else:
        unit = "ohms"
    return f"{base} {unit}"