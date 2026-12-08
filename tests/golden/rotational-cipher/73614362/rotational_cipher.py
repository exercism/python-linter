"""Rotate chipher"""
def rotate(text, key):
    """Rotate chipher"""

    alfabet = "abcdefghijklmnopqrstuvwxyz"
    ALFA = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    return_text = ""
    lower_key = 0
    upper_key = 0

    for char in text:
        if char.islower() and alfabet.find(char) > -1:
            lower_key = alfabet.find(char)
            if lower_key + key >= len(alfabet):
                return_text = return_text + alfabet[lower_key + key - len(alfabet) ]
            else:
                return_text = return_text + alfabet[lower_key + key]
        elif char.isupper() and ALFA.find(char) > -1:
            upper_key = ALFA.find(char)
            if upper_key + key >= len(ALFA):
                return_text = return_text + ALFA[upper_key + key - len(ALFA)]
            else:
                return_text = return_text + ALFA[upper_key + key]
        else:
            return_text = return_text + char
                    
    return return_text