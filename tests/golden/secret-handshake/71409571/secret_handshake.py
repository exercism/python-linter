def commands(binary_str):
    commands = []

    if binary_str[4] == '1':
        commands.append('wink')
    if binary_str[3] == '1':
        commands.append('double blink')
    if binary_str[2] == '1':
        commands.append('close your eyes')
    if binary_str[1] == '1':
        commands.append('jump')
    if binary_str[0] == '1':
        coomands=commands.reverse()

    return commands
    
        
        
