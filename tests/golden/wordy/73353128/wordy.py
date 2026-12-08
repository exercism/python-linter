import re

def answer(question):
    znack = {
        "plus": "+",
        "minus": "-",
        "multiplied": "*",
        "divided": "/",
    }
    
    pattern = r"^[+-]?\d+$"
    array = [znack.get(x,x) for x in question[:-1].split() if re.match(pattern,x) or x in ["plus","minus","cubed","multiplied","divided"]]
    
    if "cubed" in array:
        raise ValueError("unknown operation")

    mass = ["(" for x in array if x in ["+","-","*","/"]]

    for i in range(len(array)):
        if array[0] in ["+","-","*","/"] or array[-1] in ["+","-","*","/"]:
            raise ValueError("syntax error")
        mass.append(array[i])
        if i % 2 == 0 and len(array) > 2 and i != 0:
            mass.append(")")
    try:
        result = eval("".join(mass))
    except:
        raise ValueError("syntax error")
        
    return result