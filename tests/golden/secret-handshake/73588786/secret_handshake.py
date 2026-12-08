"""Code string to actions"""
def commands(binary_str):
    """Return actions for the binary code string"""
    code = int(binary_str, 2)
    action_map = {1: 'wink', 2: 'double blink', 4: 'close your eyes', 8: 'jump'}
    result = []
    if code & 16 != 16:
        for action in action_map:
            if code & action == action:
                result.append(action_map[action])
    else:
        for action in reversed(action_map):
            if code & action == action:
                result.append(action_map[action])
    return result
