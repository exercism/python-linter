def commands(binary_str):
    actions = list()
    split_actions = list(binary_str)
    for idx, action in enumerate(reversed(split_actions)):
        match idx:
            case 0:
                actions.append("wink") if action == '1' else ''
            case 1:
                actions.append("double blink") if action == '1' else ''
            case 2:
                actions.append("close your eyes") if action == '1' else ''
            case 3:
                actions.append("jump") if action == '1' else ''
            case 4:
                actions.reverse() if action == '1' else ''

    return actions
