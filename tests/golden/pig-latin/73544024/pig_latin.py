def translate(text):
    if not text.isalpha():
        words = text.split()
        text = ''
        for i in range(len(words)):
            words[i] = translate(words[i])
            text += words[i] + " "
        text = text[:-1]
        return text
    else:    
        if text[0] in ['a','e','i','o','u'] or text[0:2] == 'xr' or text[0:2] == 'yt':
            text = text + 'ay'
            
        elif text[0].isalpha():
            if text.startswith("y"):
                text = text.removeprefix("y")
                text += "y"
            while text[0].isalpha() and text[0] not in ['a','e','i','o','u']:
                if text.startswith("qu"):
                    text = text.removeprefix("qu")
                    text += "qu"
                    break
                elif text.startswith("y"):
                    break
                text += text[0]
                text = text[1:]
            text += "ay"
        return text