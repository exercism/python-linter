def startsWithVowel(text):
    if text[0] == "a" or text[0] == "e" or text[0] == "i" or text[0] == "o" or text[0] == "u":
        return True
    else:
        return False

def startsWithConsonant(text):
    if text[0] == "a" or text[0] == "e" or text[0] == "i" or text[0] == "o" or text[0] == "u":
        return False
    else:
        return True

def translate(text):
    result = ""
    words = []
    if True:
        inspectedIndex = 0
        inspectedCharacter = ""
        newWord = ""
        while inspectedIndex < len(text):
            inspectedCharacter = text[inspectedIndex]
            if not inspectedCharacter == " ":
                newWord += inspectedCharacter
            else:
                words.append(newWord)
                newWord = ""
            inspectedIndex += 1
        if inspectedIndex == len(text):
            words.append(newWord)
    while words:
        newText = words.pop()
        if (newText[0] + newText[1]) == "xr" or (newText[0] + newText[1]) == "yt":
            newText = newText + "ay"
        elif startsWithVowel(text):
            newText = newText + "ay"
        else:
            yAsAVowel = False
            if True:
                inspectedIndex = 1
                inspectedCharacter = newText[inspectedIndex]
                while inspectedIndex < len(newText) and startsWithConsonant(inspectedCharacter):
                    if inspectedCharacter == "y":
                        yAsAVowel = True
                    inspectedIndex += 1
                    if inspectedIndex < len(newText):
                        inspectedCharacter = newText[inspectedIndex]            
            rounds = 0
            while (startsWithConsonant(newText) and not (yAsAVowel and newText[0] == "y")) and rounds < len(newText):
                quickText = ""
                if (newText[0] + newText[1]) == "qu":
                    count = 1
                    for i in range(len(newText)-2):
                        count += 1
                        quickText = quickText + newText[count]
                    newText = quickText + "qu"
                else:
                    count = 0
                    firstCharacter = newText[0]
                    for i in range(len(newText)-1):
                        count += 1
                        quickText = quickText + newText[count]
                    newText = quickText + firstCharacter
                rounds += 1
            newText = newText + "ay"
        if words:
            result = " " + newText + result
        else:
            result = newText + result
    return result
    
"""
def translate(text):
    result = ""
    multipleWords = True
    words = []
    while multipleWords:
        if True:
            inspectedIndex = 0
            inspectedCharacter = ""
            while inspectedIndex < len(text):
                inspectedCharacter = text[inspectedIndex]
                if not inspectedCharacter == " ":
                    
        if True:
        count = 0
        for i in range(len(text)):
            if text[count] == " ":
                multipleWords = True
            count += 1
    
    return newText
    """