COLORS = [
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


def value(colors):
    first_two = colors[:2]
    digits = [str(COLORS.index(color)) for color in first_two]
    return int("".join(digits))