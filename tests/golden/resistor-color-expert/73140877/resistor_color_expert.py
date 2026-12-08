def resistor_label(colors):
    # Caso especial: Resistencia de una sola banda (solo negra)
    if len(colors) == 1 and colors[0] == "black":
        return "0 ohms"

    bands = [
        "black", "brown", "red", "orange", "yellow", 
        "green", "blue", "violet", "grey", "white"
    ]
    
    tolerancias = {
        "grey": 0.05,
        "violet": 0.1,
        "blue": 0.25,
        "green": 0.5,
        "brown": 1,
        "red": 2,
        "gold": 5,
        "silver": 10
    }

    # Determinamos la lógica según la cantidad de bandas
    if len(colors) == 4:
        # 4 bandas: 2 dígitos + multiplicador + tolerancia
        valor_base = bands.index(colors[0]) * 10 + bands.index(colors[1])
        multiplicador = bands.index(colors[2])
        tolerancia = tolerancias[colors[3]]
        
    elif len(colors) == 5:
        # 5 bandas: 3 dígitos + multiplicador + tolerancia
        valor_base = (bands.index(colors[0]) * 100 + 
                      bands.index(colors[1]) * 10 + 
                      bands.index(colors[2]))
        multiplicador = bands.index(colors[3])
        tolerancia = tolerancias[colors[4]]

    # Calculamos el total de ohmios
    total = valor_base * (10 ** multiplicador)

    # Escalamos el valor a la unidad correcta usando división normal (/)
    if total >= 1_000_000_000:
        valor = total / 1_000_000_000
        unidad = "gigaohms"
    elif total >= 1_000_000:
        valor = total / 1_000_000
        unidad = "megaohms"
    elif total >= 1_000:
        valor = total / 1_000
        unidad = "kiloohms"
    else:
        valor = total
        unidad = "ohms"

    # Truco de formato: si el número no tiene decimales reales (ej: 33.0), lo convertimos a entero (33)
    # Si tiene decimales reales (ej: 3.3), lo dejamos intacto
    if valor == int(valor):
        valor = int(valor)

    return f"{valor} {unidad} ±{tolerancia}%"