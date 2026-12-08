import re

def translate(text):
    if len(text.split()) > 1:
        return " ".join(map(lambda phrase: translate(phrase), text.split()))
    
    if matches_rule_1(text):
        return text + "ay"
    if matches_rule_3(text):
        match = matches_rule_3(text)
        return text[match.end():] + text[match.start():match.end()] + "ay"
    if matches_rule_4(text):
        match = matches_rule_4(text)
        return text[match.end()-1:] + text[match.start():match.end()-1] + "ay"
    if matches_rule_2(text):
        match = matches_rule_2(text)
        return text[match.end():] + text[match.start():match.end()] + "ay"
    

def matches_rule_1(text):
    return re.search(r'^[aeiou]|^xr|^yt', text)

def matches_rule_2(text):
    return re.search(r'^[^aeiou]+', text)

def matches_rule_3(text):
    return re.search(r'^[^aeiou]*qu', text)

def matches_rule_4(text):
    return re.search(r'^[^aeiou]+y', text)
