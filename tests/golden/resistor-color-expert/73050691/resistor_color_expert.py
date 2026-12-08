def resistor_label(colors):
    # Dicionário de valores numéricos para os dígitos e multiplicadores
    color_map = {
        "black": 0,
        "brown": 1,
        "red": 2,
        "orange": 3,
        "yellow": 4,
        "green": 5,
        "blue": 6,
        "violet": 7,
        "grey": 8,
        "white": 9
    }
    
    # Dicionário de tolerâncias para a última banda
    tolerance_map = {
        "grey": 0.05,
        "violet": 0.1,
        "blue": 0.25,
        "green": 0.5,
        "brown": 1.0,
        "red": 2.0,
        "gold": 5.0,
        "silver": 10.0
    }
    
    # Caso especial para 1 banda (ex: ["black"])
    if len(colors) == 1:
        return "0 ohms"
        
    # Extrair a tolerância (última banda)
    tolerance_color = colors[-1]
    tolerance_val = tolerance_map[tolerance_color]
    
    # As bandas restantes (excluindo a última)
    bands = colors[:-1]
    
    if len(bands) == 3:
        # Resistência de 4 bandas: 2 dígitos + 1 multiplicador
        val1 = color_map[bands[0]]
        val2 = color_map[bands[1]]
        base_value = (val1 * 10) + val2
        zeros = color_map[bands[2]]
        total_ohms = base_value * (10 ** zeros)
        
    elif len(bands) == 4:
        # Resistência de 5 bandas: 3 dígitos + 1 multiplicador
        val1 = color_map[bands[0]]
        val2 = color_map[bands[1]]
        val3 = color_map[bands[2]]
        base_value = (val1 * 100) + (val2 * 10) + val3
        zeros = color_map[bands[3]]
        total_ohms = base_value * (10 ** zeros)
    
    # Formatação do valor em ohms com as unidades métricas apropriadas
    if total_ohms >= 1_000_000_000:
        value_str = f"{total_ohms / 1_000_000_000:g} gigaohms"
    elif total_ohms >= 1_000_000:
        value_str = f"{total_ohms / 1_000_000:g} megaohms"
    elif total_ohms >= 1_000:
        value_str = f"{total_ohms / 1_000:g} kiloohms"
    else:
        value_str = f"{total_ohms} ohms"
        
    # Formatação da tolerância (remove casas decimais desnecessárias se for inteiro, ex: 1.0% -> 1%)
    if tolerance_val.is_integer():
        tol_str = f"{int(tolerance_val)}%"
    else:
        tol_str = f"{tolerance_val}%"
        
    return f"{value_str} ±{tol_str}"