def resistor_label(colors):
    lst=["black","brown","red","orange","yellow","green","blue","violet","grey","white"]
    dct_1={"grey":0.05,"violet":0.1,"blue":0.25,"green":0.5,"brown":1,"red":2,"gold":5,"silver":10}
    dct={9:"giga",6:"mega",3:"kilo"}
    x = ((lst.index(colors[0]) * 10 + lst.index(colors[1]))*10**(lst.index(colors[-2]))) if len(colors)==4 else ((lst.index(colors[0]) * 100 + lst.index(colors[1])*10 +lst.index(colors[2]))*10**(lst.index(colors[-2]))) if len(colors)==5 else (lst.index(colors[0]))
    return (next((f"{x/10**i:g} {dct[i]}ohms" for i in dct if len(str(x))>i),f"{str(x)} ohms")+(f" ±{dct_1[colors[-1]]}%" if len(colors)>1 else f""))
