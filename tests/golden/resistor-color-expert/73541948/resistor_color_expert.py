def resistor_label(colors):
    lista = [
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
    if len(colors) == 4:
        lunghezza = 4
    elif len(colors) == 5:
        lunghezza = 5
    elif len(colors) == 1:
        return str(lista.index(colors[0])) + " ohms"

    tolleranze = {
        "grey" : " ±0.05%",
        "violet" : " ±0.1%",
        "blue" : " ±0.25%",
        "green" : " ±0.5%",
        "brown" : " ±1%",
        "red" : " ±2%",
        "gold" : " ±5%",
        "silver" : " ±10%"
    }
    

    risultato = ""
    # scrivo il numero dei primi colori
    for item in colors:
        risultato += str(lista.index(item))
        if lunghezza == 4 and len(risultato) == 2:
            potenza = lista.index(colors[2])
            tolleranza = tolleranze[colors[3]]
            break
        if lunghezza == 5 and len(risultato) == 3:
            potenza = lista.index(colors[3])
            tolleranza = tolleranze[colors[4]]
            break

    # aggiungo la potenza data dal terzo colore
    risultato = float(risultato) * (10**potenza)

    # calcolo unità di misura
    if risultato >= 10**9:
        risultato /= 10**9
        misura = " gigaohms"
    elif risultato >= 10**6:
        risultato /= 10**6
        misura = " megaohms"
    elif risultato >= 10**3:
        risultato /= 10**3
        misura = " kiloohms"
    else:
        misura = " ohms"

    if risultato.is_integer():
        risultato = int(risultato)
    
    risultato = str(risultato) + misura + tolleranza
    
    
    return risultato
    