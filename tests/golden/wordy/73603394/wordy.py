keywords = {"What is": "", "?": "", " plus": " +", " minus": " -", "multiplied by": "*", "divided by": "/"  }
def answer(question):
    
    if not question.startswith("What is") and question.endswith("?"):
        raise ValueError("unknown operation")
    for word in keywords:
        question = question.replace(word, keywords.get(word))

       
    lis= question.split()
    final = 0

    if len(lis) < 1:
        raise ValueError("syntax error")
    while len(lis) > 1:
        if len(lis) == 2 and lis[1].isdigit() : raise ValueError("syntax error")
        elif len(lis) == 2 and lis[1] not in '-+*/': raise ValueError("unknown operation")

        
        try: x, op, y , *rest = lis
        except: raise ValueError("syntax error")
        try: 
            x = int(x)
            y = int(y)
        except:
            raise ValueError("syntax error")

        temp = 0
        if op not in '-+*/':
            raise ValueError("syntax error")
        else:
            
            if op == '+': temp = x+y
            elif op == "-": temp = x-y
            elif op == "/": temp = x/y
            elif op == "*": temp = x*y
        lis = [temp] + rest
    
    final = int(lis[0])
    return final 
