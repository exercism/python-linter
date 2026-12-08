def encode(numbers):
    result = []

    for number in numbers:
        group = [number & 0x7F]
        number >>= 7

        while number:
            group.append((number & 0x7F) | 0x80)
            number >>= 7
            
        result.extend(reversed(group))
    
    return result
    
        
        


def decode(bytes_):
    result = []
    number = 0

    for byte in bytes_:
        number = (number << 7) | (byte & 0x7F)

        if not (byte & 0x80):
            result.append(number)
            number = 0

    if bytes_ and bytes_[-1] & 0x80:
        raise ValueError("incomplete sequence")

    return result
        