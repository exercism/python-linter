"""Docstring"""
def answer(question):
    """Docstring"""
    def operation(number_one,type_it,number_two):
        operation = {'plus': '+',
                     'minus': '-',
                     'multiplied': '*',
                     'divided': '/',
                    }
        sentence = str(number_one) + operation[type_it] + str(number_two)
        return eval(sentence)                 
    operation_code = ['plus','minus','multiplied','divided']
    question_clone = question
    question_clone = question_clone.replace('What is ','')
    question_clone = question_clone.replace('?','')
    question_clone = question_clone.split(' ')
    other = []
    number = []
    operator = []
    key_num = []
    key_operator = []
    key_other = []
    for index,word in enumerate(question_clone):
        try:
            if isinstance(int(word),int):
                number.append(int(word))
                key_num.append(index)
        except ValueError:
            if word in operation_code:
                operator.append(word)
                key_operator.append(index)
            else:
                other.append(word)
                key_other.append(index)
    result = 0
    if any(num_one - num_two == 1 for num_one,num_two in zip(key_num[1:],key_num[:-1])):
        raise ValueError('syntax error')
    if any(opt_one - opt_two == 1 for opt_one,opt_two in zip(key_operator[1:],key_operator[:-1])):
        raise ValueError('syntax error')
    if len(number) == 0:
        raise ValueError('syntax error')
    if question_clone[-1] in operation_code:
        raise ValueError('syntax error')
    
    if len(other) != 0 and len(operator) == 0:
        raise ValueError('unknown operation')
    for index,word in enumerate(operator):
        if result == 0:
            result += operation(number[index],word,number[index+1])
        else:
            result = operation(result,word,number[index+1])

    if len(operator) == len(other) == 0:
        result += number[0]
    return result
    
      
    


    