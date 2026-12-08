
def encode(numbers):
    result = []

    for number in numbers:
        if number < 0 or number > 0xFFFFFFFF:
            raise ValueError("number must be a 32-bit unsigned integer")

        # Zero is represented by a single zero byte
        if number == 0:
            result.append(0)
            continue

        chunks = []

        # Extract 7-bit chunks
        while number > 0:
            chunks.append(number & 0x7F)
            number >>= 7

        # Reverse to get most significant chunk first
        chunks.reverse()

        # Set continuation bit on all but the last byte
        for i in range(len(chunks) - 1):
            result.append(chunks[i] | 0x80)

        result.append(chunks[-1])

    return result


def decode(bytes_):
    result = []
    number = 0

    for byte in bytes_:
        number = (number << 7) | (byte & 0x7F)

        # If continuation bit is clear, the number is complete
        if (byte & 0x80) == 0:
            result.append(number)
            number = 0

    # A continuation bit was set, but no next byte arrived
    if number != 0 or (bytes_ and bytes_[-1] & 0x80):
        raise ValueError("incomplete sequence")

    return result
