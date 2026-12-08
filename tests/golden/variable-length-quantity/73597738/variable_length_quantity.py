
def encode(numbers):
    result = []

    for number in numbers:
        if number < 0 or number > 0xFFFFFFFF:
            raise ValueError("number must be a 32-bit unsigned integer")

        # Zero is represented by one byte
        if number == 0:
            result.append(0)
            continue

        # Extract 7-bit groups
        bytes_list = []

        while number > 0:
            bytes_list.append(number & 0x7F)
            number >>= 7

        # Reverse to get most significant group first
        bytes_list.reverse()

        # Set continuation bit on all but the last byte
        for i in range(len(bytes_list) - 1):
            bytes_list[i] |= 0x80

        result.extend(bytes_list)

    return result


def decode(bytes_):
    result = []
    number = 0
    incomplete = False

    for byte in bytes_:
        if byte < 0 or byte > 255:
            raise ValueError("byte must be between 0 and 255")

        incomplete = bool(byte & 0x80)

        number = (number << 7) | (byte & 0x7F)

        if not incomplete:
            if number > 0xFFFFFFFF:
                raise ValueError("number exceeds 32-bit unsigned integer")

            result.append(number)
            number = 0

    if incomplete:
        raise ValueError("incomplete sequence")

    return result
