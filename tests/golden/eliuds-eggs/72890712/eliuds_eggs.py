def egg_count(display_value):
    binary = []
    while display_value >= 1:
        if display_value % 2 == 1:
            binary.append(1)
        if display_value % 2 == 0:
            binary.append(0)
        display_value = display_value // 2

    if not 1 in binary:
        return 0

    return binary.count(1)