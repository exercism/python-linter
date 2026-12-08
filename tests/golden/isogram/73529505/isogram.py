def is_isogram(phrase):
    letter_list = [[chr(i), 0 ] for i in range(97, 123)]
    for letter in phrase:
        letter_list_pos = ord(letter.lower()) - 97
        if letter_list_pos < 0 or letter_list_pos > 26:
            continue
        elif letter_list[letter_list_pos][1] == 0:
            letter_list[letter_list_pos][1] += 1
        else:
            return False

    return True
    
        