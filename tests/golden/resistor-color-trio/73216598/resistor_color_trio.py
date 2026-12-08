def label(colors):
    resistor_colors ={
        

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
    ohms ={
        "black": 10 ** 0,
        "brown": 10 ** 1,
        "red": 10**2,
        "orange": 10**3,
        "yellow": 10**4,
        "green": 10**5,
        "blue": 10**6,
        "violet": 10**7,
        "grey": 10**8,
        "white": 10**9
    }
    amount = []
    org_color = []
    for color in colors:
        amount.append(str(resistor_colors[color]))
        org_color.append(str(color))
    amount= amount[0], amount[1]
    amount = int("".join(amount))
    
    amount = amount * ohms[org_color[2]]
    if amount < 1000:
        unit = 'ohms'
    elif 1000 <= amount < 1000000:
        amount = amount // 1000
        unit = 'kiloohms'
    elif 1000000 <= amount < 1000000000:
        amount = amount // 1000000
        unit = 'megaohms'
    elif 1000000000 <= amount < 1000000000000:
        amount = amount // 1000000000
        unit = 'gigaohms'
    amount = str(amount)

    return (amount + " " + unit)
    




    
    return amount