
def encode(numbers):
    result = []

    for number in numbers:
        if number < 0 or number > 0xFFFFFFFF:
            raise ValueError("Number must be a 32-bit unsigned integer")

        # Store 7-bit chunks
        chunks = [number & 0x7F]
        number >>= 7

        while number > 0:
            chunks.append((number & 0x7F) | 0x80)
            number >>= 7

        # Reverse to get most significant chunk first
        result.extend(reversed(chunks))

    return result


def decode(bytes_):
    result = []
    number = 0

    for byte in bytes_:
        if byte < 0 or byte > 255:
            raise ValueError("Invalid byte value")

        number = (number << 7) | (byte & 0x7F)

        if byte & 0x80:
            continue
        else:
            result.append(number)
            number = 0

    # Check for incomplete sequence
    if number != 0 or (bytes_ and bytes_[-1] & 0x80):
        raise ValueError("incomplete sequence")
        
    return result
