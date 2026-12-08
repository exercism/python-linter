
def egg_count(display_value):

    """
Beispiel: Umwandlung der Zahl 13

• \(13 \div 2 = 6\) Rest 1
• \(6 \div 2 = 3\) Rest 0
• \(3 \div 2 = 1\) Rest 1
• \(1 \div 2 = 0\) Rest 1

"""
    """Input:
    display_value: int, in decimal
    
    Output:
    int: number of eggs in the coop
    
    First turn the decimal number into a binary one and count all the 1s"""

    # decimal to binary:
    list = []
    while display_value // 2 != 0: 
        rest = display_value % 2
        display_value = display_value // 2
        list.append(rest)
    if display_value // 2 == 0:
        list.append(display_value % 2)
    list = reversed(list)

    count = 0
    for index in list: 
        if index == 1:
            count += 1
    return count
