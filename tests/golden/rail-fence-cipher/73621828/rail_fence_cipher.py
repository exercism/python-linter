
def encode(message, rails):
    if rails == 1:
        return message

    fence = [[] for _ in range(rails)]

    row = 0
    direction = 1

    for char in message:
        fence[row].append(char)

        if row == 0:
            direction = 1
        elif row == rails - 1:
            direction = -1

        row += direction

    return "".join("".join(line) for line in fence)


def decode(encoded_message, rails):
    if rails == 1:
        return encoded_message

    length = len(encoded_message)

    # Find the rail position for each character
    pattern = []
    row = 0
    direction = 1

    for _ in range(length):
        pattern.append(row)

        if row == 0:
            direction = 1
        elif row == rails - 1:
            direction = -1

        row += direction

    # Count how many characters belong to each rail
    counts = [pattern.count(r) for r in range(rails)]

    # Split the encoded message into its rail sections
    fence = []
    index = 0

    for count in counts:
        fence.append(list(encoded_message[index:index + count]))
        index += count

    # Read characters following the zigzag pattern
    positions = [0] * rails
    result = []

    for r in pattern:
        result.append(fence[r][positions[r]])
        positions[r] += 1

    return "".join(result)

