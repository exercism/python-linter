def decode(string: str) -> str:
    data = list(string)
    output = []
    multiplier = 0
    while data:
        current = data.pop(0)
        if current.isdigit():
            multiplier = 10 * multiplier + int(current)
        else:
            output.append(current * max(multiplier, 1))
            multiplier = 0

    return "".join(output)


def encode(string: str) -> str:
    data = list(string)
    output = []
    previous, count = None, 0

    append = lambda value: output.append(
        value if count == 1 else f"{count}{value}"
    )
    
    while data:
        current = data.pop(0)
        if not previous or previous == current:
            count += 1
        else:
            append(previous)
            count = 1
        previous = current    
        if not data:
            append(previous)

    return "".join(output)
        
        
        
