COLORS = ["black", "brown", "red", "orange", "yellow",
          "green", "blue", "violet", "grey", "white"]

VORSILBEN = ["", "kilo", "mega", "giga"]


TOLERANZ = {"grey": "0.05%", "violet": "0.1%", "blue": "0.25%",
            "green": "0.5%", "brown": "1%", "red": "2%", "gold": "5%", "silver": "10%"}


def resistor_label(colors):
    if len(colors) == 1:
        return "0 ohms"

    if len(colors) == 4:
        erste = COLORS.index(colors[0])
        zweite = COLORS.index(colors[1])
        nullen = COLORS.index(colors[2])
        ohm = (erste * 10 + zweite) * (10 ** nullen)
        toleranz = TOLERANZ[colors[3]]

    if len(colors) == 5:
        erste = COLORS.index(colors[0])
        zweite = COLORS.index(colors[1])
        dritte = COLORS.index(colors[2])
        nullen = COLORS.index(colors[3])
        ohm = (erste * 100 + zweite * 10 + dritte) * (10 ** nullen)
        toleranz = TOLERANZ[colors[4]]

    stufe = 0
    while ohm >= 1000:
        ohm /= 1000
        stufe += 1

    if ohm == int(ohm):
        ohm = int(ohm)

    return f"{ohm} {VORSILBEN[stufe]}ohms ±{toleranz}"