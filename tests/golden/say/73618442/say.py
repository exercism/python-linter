ones = [
    "zero", "one", "two", "three", "four",
    "five", "six", "seven", "eight", "nine",
    "ten", "eleven", "twelve", "thirteen", "fourteen",
    "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"
]
tens = [
    "", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"
]



def hundreds(number):
    h, rest = divmod(number, 100)
    if h == 0:
        return smaller(rest)
    elif h > 0 and rest == 0:
        return f"{ones[h]} hundred"
    else:
        return f"{ones[h]} hundred {smaller(rest)}"
    


def smaller(number):
    
    if number < 20:
        return ones[number]
    else:
        t, o = divmod(number, 10) #if num = 42, t = 40, o = 2
        if o > 0:
            return (f"{tens[t]}-{ones[o]}")
        else:
            return (tens[t])

def say(number):
    if number > 999999999999 or number < 0:
        raise ValueError("input out of range")
    elif number == 0:
        return ones[number]
    b, rest = divmod(number, 1000000000)              # b = billions, rest = everything below
    if b > 0 and rest == 0:                           # exact billions, e.g. 2,000,000,000
        return f"{say(b)} billion"
    elif b > 0:                                       # billions plus a remainder
        return f"{say(b)} billion {say(rest)}"
    
    m, rest = divmod(number, 1000000)
    if m == 0:
        t, restT = divmod(rest, 1000)
        if t == 0:
            return(f"{hundreds(restT)}")
        elif t > 0 and restT == 0:
            return(f"{hundreds(t)} thousand")
        else:
            return(f"{hundreds(t)} thousand {hundreds(restT)}")
    elif m > 0 and rest == 0:
        return f"{say(m)} million"
    else:
        return f"{say(m)} million {say(rest)}"
        