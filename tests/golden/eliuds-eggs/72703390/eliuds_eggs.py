def egg_count(display_value):
    binary = ""
    while True:
        if display_value == 0:
            break
        binary += str(display_value%2)
        display_value //= 2
    return binary.count("1")
    
