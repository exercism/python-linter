def encode(numbers):
    """Encode a list of integers into variable-length quantity bytes."""
    result = []
    for number in numbers:
        chunk = [number & 0x7F]
        number >>= 7
        while number:
            chunk.append((number & 0x7F) | 0x80)
            number >>= 7
        result.extend(reversed(chunk))
    return result


def decode(bytes_):
    """Decode variable-length quantity bytes into a list of integers."""
    result = []
    value = 0
    in_sequence = False
    for byte in bytes_:
        in_sequence = True
        value = (value << 7) | (byte & 0x7F)
        if not byte & 0x80:
            result.append(value)
            value = 0
            in_sequence = False
    if in_sequence:
        raise ValueError("incomplete sequence")
    return result
