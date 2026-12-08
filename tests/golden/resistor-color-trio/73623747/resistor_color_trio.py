COLORS = ["black", "brown", "red", "orange", "yellow",
          "green", "blue", "violet", "grey", "white"]

UNITS = ["ohms", "kiloohms", "megaohms", "gigaohms"]

def label(colors):
    first, second, multiplier = (COLORS.index(c) for c in colors[:3])
    value = (first * 10 + second) * 10 ** multiplier

    unit = 0
    while value and value % 1000 == 0 and unit < len(UNITS) - 1:
        value //= 1000
        unit += 1

    return f"{value} {UNITS[unit]}"