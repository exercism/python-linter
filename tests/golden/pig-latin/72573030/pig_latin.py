VOWELS = ("a", "e", "i", "o", "u")
CONSONANTS = "bcdfghjklmnpqrstvwxyz"
RULE1 = ("xr", "yt")


def translate(text: str) -> str:
    if " " in text:
        string_list = text.split()
        string_list_translated = []
        for string in string_list:
            if rule_one(string):
                string_list_translated.append(rule_one(string))
                continue
            if rule_two(string):
                string_list_translated.append(rule_two(string))
                continue
            if rule_three(string):
                string_list_translated.append(rule_three(string))
                continue
            if rule_four(string):
                string_list_translated.append(rule_four(string))
                continue
        return " ".join(string_list_translated)
    else:
        if rule_one(text):
            return rule_one(text)
        if rule_two(text):
            return rule_two(text)
        if rule_three(text):
            return rule_three(text)
        if rule_four(text):
            return rule_four(text)
    return ""

    
def rule_one(text: str, vowels=VOWELS, extraregex=RULE1) -> str | None:
    if text.startswith(vowels, 0, 1) or text.startswith(extraregex):
        return text + "ay"
    return None


def rule_two(text: str, vowels=VOWELS) -> str | None:
    if not text.startswith(vowels, 0, 1) and not text.startswith(RULE1):
        temp_list = [text.index(letter) for letter in vowels if letter in text]
        temp_list.sort()
        if temp_list:
            concatenated_text = text[0: temp_list[0]]
            if "y" in concatenated_text and concatenated_text[0] != "y":
                return None
            elif "q" in concatenated_text and text.__contains__("qu"):
                return None
            return text.removeprefix(concatenated_text) + concatenated_text + "ay"
    return None

        

        

def rule_three(text: str, vowels=VOWELS) -> str | None:
    if text.__contains__("qu"):
       start_index = text.index("qu")
       concatenated_text = text[: start_index]
       if any(letter in vowels for letter in concatenated_text):
           return None
       else: 
           return text.removeprefix(concatenated_text + "qu") + concatenated_text + "qu" + "ay"
    return None 
    
def rule_four(text: str, vowels=VOWELS) -> str | None:
    if text.__contains__("y"):
        start_index = text.index("y")
        concatenated_text = text[: start_index]
        if any(letter in vowels for letter in concatenated_text):
            return None
        else: 
            return text.removeprefix(concatenated_text) + concatenated_text + "ay"
    return None 