def rotate(text, key):
    lowercase_letters = 'abcdefghijklmnopqrstuvwxyz'
    uppercase_letters = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'

    rotated_string = ''
    for char in text:
        if not char.isalpha():
            rotated_string += char
        if char.isalpha():
            char_index = lowercase_letters.find(char.lower()) 
            rotated_index = (char_index + key) % 26
            if char.isupper():
                rotated_char = uppercase_letters[rotated_index]
            elif char.islower():
                rotated_char = lowercase_letters[rotated_index]
            rotated_string += rotated_char

    return rotated_string
    
