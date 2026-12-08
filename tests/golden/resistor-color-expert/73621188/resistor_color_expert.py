def resistor_label(colors):
    COLORS = ["black", "brown", "red", "orange", "yellow",
              "green", "blue", "violet", "grey", "white"]
    tol_map = {
        "grey": "0.05%",
        "violet": "0.1%",
        "blue": "0.25%",
        "green": "0.5%",
        "brown": "1%",
        "red": "2%",
        "gold": "5%",
        "silver": "10%"
    }
    prefixes = [
        (1_000_000_000, "giga"),
        (1_000_000, "mega"),
        (1_000, "kilo"),
        (1, ""),
    ]

    # 1 band case: only black
    if len(colors) == 1:
        return "0 ohms"

    if len(colors) == 4:
        d1 = COLORS.index(colors[0])
        d2 = COLORS.index(colors[1])
        exp = COLORS.index(colors[2])
        tol = tol_map[colors[3]]
        value = (d1 * 10 + d2) * (10 ** exp)
    elif len(colors) == 5:
        d1 = COLORS.index(colors[0])
        d2 = COLORS.index(colors[1])
        d3 = COLORS.index(colors[2])
        exp = COLORS.index(colors[3])
        tol = tol_map[colors[4]]
        value = (d1 * 100 + d2 * 10 + d3) * (10 ** exp)
    else:
        raise ValueError("invalid band count")

    # scale unit
    num = value
    unit = "ohms"
    for divisor, pre in prefixes:
        if value >= divisor:
            num = value / divisor
            unit = f"{pre}ohms"
            break

    if num.is_integer():
        num = int(num)

    return f"{num} {unit} ±{tol}"
    pass
