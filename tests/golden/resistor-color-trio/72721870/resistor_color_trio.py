def label(colors):
    resistor_dict = [
                "black",
                "brown",
                "red",
                "orange",
                "yellow",
                "green",
                "blue",
                "violet",
                "grey",
                "white"
            ]

    resistance_value = [resistor_dict.index(colour) for colour in colors[:3]]
    print(resistance_value)
    for i in range(resistance_value[2]):
        resistance_value.append(0)
    resistance_value.pop(2)

    correct_resistance = "".join(str(x) for x in resistance_value)
    print(correct_resistance)

    if int(correct_resistance) >= 1000000000:
        return f"{(int(correct_resistance) / 1000000000).__round__()} gigaohms"
    elif int(correct_resistance) >= 1000000:
        return f"{(int(correct_resistance) / 1000000).__round__()} megaohms"
    elif int(correct_resistance) >= 1000:
        return f"{(int(correct_resistance) / 1000).__round__()} kiloohms"
    else:
        return f"{(int(correct_resistance)).__round__()} ohms"
