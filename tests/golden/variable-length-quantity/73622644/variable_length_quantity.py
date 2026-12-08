
def encode(numbers):
    result = []

    for number in numbers:
        if number == 0:
            result.append(0)
            continue

        bytes_list = []

        # Extract 7-bit groups
        while number > 0:
            bytes_list.append(number & 0x7F)
            number >>= 7

        # Reverse to get the correct order
        bytes_list.reverse()

        # Set the continuation bit on all but the last byte
        for byte in bytes_list[:-1]:
            result.append(byte | 0x80)

        result.append(bytes_list[-1])

    return result


def decode(bytes_):
    result = []
    value = 0

    for byte in bytes_:
        # Add the 7 significant bits
        value = (value << 7) | (byte & 0x7F)

        # If continuation bit is clear, the number is complete
        if byte & 0x80 == 0:
            result.append(value)
            value = 0

    # Check for incomplete sequence
    if value != 0 or (bytes_ and bytes_[-1] & 0x80):
        raise ValueError("incomplete sequence")

    return result
