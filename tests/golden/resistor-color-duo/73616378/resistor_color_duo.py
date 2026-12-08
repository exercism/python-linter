def value(colors):
    
    colorMap = {
        "black":0,
        "brown":1,
        "red":2,
        "orange":3,
        "yellow":4,
        "green":5,
        "blue":6,
        "violet":7,
        "grey":8,
        "white":9,
    }
    if len(colors) == 0:
        return ""
    elif len(colors) == 1:
        return colorMap[colors[0]]
    else:
        return int(str(colorMap[colors[0]])+str(colorMap[colors[1]]))
