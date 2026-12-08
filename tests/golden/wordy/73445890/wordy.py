def answer(question):
    question = question.replace('What is ', '')
    question = question.replace('?', '')
    words = question.split()
    
    # check whether operation is defined or not
    if not words:
        raise ValueError('syntax error')
   
    
    #check if integer value is given
    try:
        x = int(words[0])
    except:
        raise ValueError('syntax error')
    
    words = words[1:]
    while words:
        operation = words.pop(0)
        if operation == 'plus':
            try :
                y = words.pop(0)
                x += int(y)
            except:
                raise ValueError('syntax error')
        elif operation == 'minus':
            try :
                y = words.pop(0)
                x -= int(y)
            except:
                raise ValueError('syntax error')
        elif operation == 'multiplied':
            if words.pop(0) != 'by':
                raise ValueError('unknown operation')
            try :
                y = words.pop(0)
                x *= int(y)
            except:
                raise ValueError('unknown operation')
        elif operation == 'divided':
            if words.pop(0) != 'by':
                raise ValueError('unknown operation')
            try :
                y = words.pop(0)
                x //= int(y)
            except:
                raise ValueError('unknown operation')
        elif operation == 'cubed':
            raise ValueError('unknown operation')
        else:
            raise ValueError('syntax error')

    return x
question = 'What is 0?'
try:
    print(answer(question))
except ValueError as err:
    print(err)