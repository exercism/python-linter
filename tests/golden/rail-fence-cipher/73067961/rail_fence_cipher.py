
def encode(message, rails):
    if rails == 1:
        return message

    rail_list = []
    for i in range(rails):
        rail_list.append("")

    row = 0
    direction = 1

    for char in message:
        rail_list[row] += char

        if row == 0:
            direction = 1
        elif row == rails - 1:
            direction = -1

        row += direction

    result = ""
    for rail in rail_list:
        result += rail

    return result


def decode(encoded_message, rails):
    if rails == 1:
        return encoded_message

    pattern = []
    row = 0
    direction = 1

    for char in encoded_message:
        pattern.append(row)

        if row == 0:
            direction = 1
        elif row == rails - 1:
            direction = -1

        row += direction

    rail_counts = []
    for i in range(rails):
        rail_counts.append(pattern.count(i))

    rail_list = []
    position = 0

    for count in rail_counts:
        rail_list.append(encoded_message[position:position + count])
        position += count

    result = ""
    indexes = [0] * rails

    for rail in pattern:
        result += rail_list[rail][indexes[rail]]
        indexes[rail] += 1

    return result
