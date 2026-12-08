def encode(numbers):
    result = []
    for num in numbers:
        if num == 0:
            result.append(0x0)
            continue

        chunks = []
        while num > 0:
            chunks.append(num & 0x7F)
            num >>= 7

        chunks.reverse()
        for i, chunk in enumerate(chunks):
            if i < len(chunks) - 1:
                result.append(chunk | 0x80)
            else:
                result.append(chunk & 0x7F)

    return result


def decode(bytes_):
    values = []
    current = 0
    in_sequence = False

    for byte in bytes_:
        current = (current << 7) | (byte & 0x7F)
        if byte & 0x80:
            in_sequence = True
        else:
            values.append(current)
            current = 0
            in_sequence = False

    if in_sequence:
        raise ValueError("incomplete sequence")

    return values