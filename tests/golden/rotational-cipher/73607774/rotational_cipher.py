def rotate(text, key):
    rot_text = ""
    for c in text:
        ascci_char = ord(c)
        if ascci_char >= ord('A') and ascci_char <= ord('Z'):
            rot_text = rot_text + chr((ascci_char - ord('A') + key) % 26 + ord('A'))
        elif ascci_char >= ord('a') and ascci_char <= ord('z'):
            rot_text = rot_text + chr((ascci_char - ord('a') + key) % 26 + ord('a'))
        else:
            rot_text = rot_text + c
    return rot_text