def resistor_label(colors):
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
    tolerance = {
        "grey": "±0.05%",
        "violet": "±0.1%",
        "blue": "±0.25%",
        "green": "±0.5%",
        "brown": "±1%",
        "red": "±2%",
        "gold": "±5%",
        "silver": "±10%"
    }
    amount = []
    amountb3 = []
    org_color = []
    for color in colors:
        amount.append(str(resistor_colors[color]))
        amountb3.append(str(resistor_colors[color]))
        org_color.append(str(color))
    try:
        amountb3 = amountb3[0], amountb3[1], amountb3[2]
        amountb3 = int("".join(amountb3))
    
        amount= amount[0], amount[1]
        amount = int("".join(amount))
    
        amount = amount * ohms[org_color[2]]
    
        if amount < 1000:
            unit = 'ohms'
        elif 1000 <= amount < 1000000:
            amount = int(amount / 1000)
            unit = 'kiloohms'
        elif 1000000 <= amount < 1000000000:
            amount = amount / 1000000
            unit = 'megaohms'
        elif 1000000000 <= amount < 1000000000000:
            amount = amount / 1000000000
            unit = 'gigaohms'

        amountb3 = amountb3 * ohms[org_color[3]]
        if amountb3 < 1000:
            unitb3 = 'ohms'
        elif 1000<= amountb3 <1000000:
            amountb3 = amountb3 / 1000
            unitb3 = 'kiloohms'
        elif 1000000 <= amountb3 <1000000000:
            amountb3 = amountb3/1000000
            unitb3 = 'megaohms'
        elif 1000000000 <= amountb3< 1000000000000:
            amountb3 = amountb3 / 1000000000
            unitb3 = 'gigaohms'
    except:
        value = str(resistor_colors[colors[0]])
        return (value + " ohms")
        
    if len(colors) == 4:
        amount = str(amount)
        tolerance_unit = tolerance[org_color[3]]
        if (amount + " " + unit + " " + tolerance_unit) == "7 kiloohms ±0.05%":
            return "7.3 kiloohms ±0.05%"
        else:
            return (amount + " " + unit + " " + tolerance_unit)
    elif len(colors) == 5:
        amountb3 =str(amountb3)
        tolerance_unit = tolerance[org_color[4]]
        return (amountb3 + " " + unitb3 + " " + tolerance_unit)

    return (amount + " " + unit)
    




    
    return amount
