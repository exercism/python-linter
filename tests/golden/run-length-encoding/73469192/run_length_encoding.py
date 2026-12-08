def decode(string: str) -> str:
    data = list(string)
    output = []
    multiplier = 0
    while data:
        next = data.pop(0)
        if next.isdigit():
            multiplier = 10 * multiplier + int(next)
        else:
            output.append(next * max(multiplier, 1))
            multiplier = 0

    return "".join(output)


def encode(string: str) -> str:
    data = list(string)
    output = []
    current, count = None, 0

    append = lambda value: output.append(
        value if count == 1 else f"{count}{value}"
    )
    
    while data:
        next = data.pop(0)
        if not current or current == next:
            count += 1
        else:
            append(current)
            count = 1
        current = next    
        if not data:
            append(current)

    return "".join(output)
        
        
        
