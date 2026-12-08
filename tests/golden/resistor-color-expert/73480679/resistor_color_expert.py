def resistor_label(colors):
    # Schritt 1: Bänder aufteilen
    if len(colors) > 1:
        tolerance_color = colors[-1]   # letzte Farbe ist die Toleranz
        multiplier_color = colors[-2]  # vorletzte Farbe ist der Multiplikator
        digit_colors = colors[:-2]  
    else:
        return f"0 ohms"  # alle übrigen Farben sind Ziffern

    # Schritt 2: Ziffern umwandeln und zusammensetzen
    code = ""
    for item in digit_colors:
        if item == "black":
            code += "0"
        elif item == "brown":
            code += "1"
        elif item == "red":
            code += "2"
        elif item == "orange":
            code += "3"
        elif item == "yellow":
            code += "4"
        elif item == "green":
            code += "5"
        elif item == "blue":
            code += "6"
        elif item == "violet":
            code += "7"
        elif item == "grey":
            code += "8"
        elif item == "white":
            code += "9"
        else:
            return False

    # Schritt 3: Multiplikator anwenden
    if multiplier_color== "black":
        gesamt = int(code) * 10 ** 0
    elif multiplier_color== "brown":
        gesamt = int(code) * 10 ** 1
    elif multiplier_color== "red":
        gesamt = int(code) * 10 ** 2
    elif multiplier_color== "orange":
        gesamt = int(code) * 10 ** 3
    elif multiplier_color== "yellow":
        gesamt = int(code) * 10 ** 4
    elif multiplier_color== "green":
        gesamt = int(code) * 10 ** 5
    elif multiplier_color== "blue":
        gesamt = int(code) * 10 ** 6
    elif multiplier_color== "violet":
        gesamt = int(code) * 10 ** 7
    elif multiplier_color== "grey":
        gesamt = int(code) * 10 ** 8
    elif multiplier_color== "white":
        gesamt = int(code) * 10 ** 9
    else:
        gesamt = "non valid color" 

    # Schritt 4: Toleranz bestimmen
    if tolerance_color == "grey":
        tolerance = "±0.05%"
    elif tolerance_color == "violet":
        tolerance = "±0.1%"
    elif tolerance_color == "blue":
        tolerance = "±0.25%"
    elif tolerance_color == "green":
        tolerance = "±0.5%"
    elif tolerance_color == "brown":
        tolerance = "±1%"
    elif tolerance_color == "red":
        tolerance = "±2%"
    elif tolerance_color == "gold":
        tolerance = "±5%"
    elif tolerance_color == "silver":
        tolerance = "±10%"
    else:
        tolerance = "non valid"

    # Schritt 5: Ausgabe formatieren
    # TODO: Einheit wählen (ohms, kiloohms, megaohms) je nach Gesamtwert
    # TODO: Zahl durch 1000 bzw. 1000000 teilen, überflüssige Nullen entfernen
    # TODO: Einzelnes Schwarz als "0 ohms" ausgeben
    ohm = ""
    if int(gesamt) < 1000:
        code = gesamt
        ohm = "ohms"
    elif 1000 <= int(gesamt) < 1000000:
        code = int(gesamt) / 1000
        ohm = "kiloohms"
    elif int(gesamt) >= 1000000:
        code = int(gesamt) / 1000000
        ohm = "megaohms"

    if float(code) % 1 == 0:
        return f"{int(code)} {ohm} {tolerance}"
    else:
        return f"{code} {ohm} {tolerance}"