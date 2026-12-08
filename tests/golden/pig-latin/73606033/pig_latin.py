vocal = "aeiou"
consonat = "bcdfghjklmnpqrstvwxyz"

def check_no_vocal(text):
    for c in text:
        if c in vocal:
            return False
    return True

def translate_word(text):
    if text.startswith("xr") or text.startswith("yt") or text[0] in vocal:
        return text + "ay"

    if "qu" in text and check_no_vocal(text.split("qu")[0]):
        return text.split("qu")[1] + text.split("qu")[0] + "quay"
        
    for c in text:
        if c in vocal:
            return text + "ay"
        text = text[1::] + text[0]

    if "y" in text and check_no_vocal(text.split("y")[0]):
        return "y" + text.split("y")[1] + text.split("y")[0] + "ay"
        
def translate(text):
    text_words = text.split(" ")
    phrase = ""
    for word in text_words:
        phrase = phrase + " " + translate_word(word)
    return phrase[1::]
