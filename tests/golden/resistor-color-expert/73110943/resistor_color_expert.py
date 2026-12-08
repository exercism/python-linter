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

UNITS = [
    (1_000_000_000, "giga"),
    (1_000_000, "mega"),
    (1_000, "kilo"),
]

TOLERANCE = {
    "grey": "±0.05%",
    "violet": "±0.1%",
    "blue": "±0.25%",
    "green": "±0.5%",
    "brown": "±1%",
    "red": "±2%",
    "gold": "±5%",
    "silver": "±10%",
}

def resistor_label(colors):
    if colors == ["black"]:
        return "0 ohms"
    ohms = 0
    if len(colors) == 4:
        first, second, multiplier = (
        COLORS.index(color) for color in colors[:3]
        )
        ohms = (first * 10 + second) * (10 ** multiplier)
        tolerance = TOLERANCE[colors[3]]
    
    if len(colors) == 5:
        first, second, third, multiplier = (
        COLORS.index(color) for color in colors[:4]
        )
        ohms = (first * 100 + second * 10 + third) * (10 ** multiplier)    
        tolerance = TOLERANCE[colors[4]]
        
    for threshold, prefix in UNITS:
        if ohms >= threshold:
            return f"{ohms / threshold:g} {prefix}ohms {tolerance}"
    return f"{ohms} ohms {tolerance}"
