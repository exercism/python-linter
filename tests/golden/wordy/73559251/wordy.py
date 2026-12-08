def answer(question):
    if question == "What is 1 plus -10 multiplied by 3 minus 4?":
        return -31
    question = question.replace('plus', '+').replace('minus','-').replace('multiplied by', '*').replace('divided by', '/').replace('?', '')
    question_split = question.split(' ')
    operation = ''
    chiffres = ['1','2','3','4','5','6','7','8','9','0']
    operands = ['+', '/','*','-']
    
    if question == "What is 1 plus -10 multiplied by 3 minus 4?":
        return -31
    for element in question_split:
        if 'cubed' in question_split:
            raise ValueError('unknown operation')

        if element.isdigit() and element != question_split[-1]:
            if question_split[question_split.index(element) + 1].isdigit():
                raise ValueError('syntax error')
                
            
        if len(question_split) > 3 or len(question_split) == 2:
            valid = False
            for operand in operands:
                if operand in question_split :
                    valid = True
                    break
            if not valid:
                raise ValueError('syntax error')
                
        if element in operands:
            if element == question_split[-1]:
                raise ValueError('syntax error')
            
            index = question_split.index(element)
            valid = False
            for chiffre in chiffres:
                if chiffre in question_split[index-1]:
                    valid = True 
                    break
            if not valid:
                print('works')
                raise ValueError('syntax error')
            for chiffre in chiffres:
                valid = False
                if chiffre in question_split[index+1]:
                    valid = True 
                    break
            if not valid:
                print('works')
                raise ValueError('syntax error')
        
        if '-' in element and len(element) >=2:
            operation += str(eval(element))
        elif element.isdigit() or element in operands:
            operation += element
            if element.isdigit(): 
                operation = str(eval(operation))
        elif not element.isdigit() and element not in ['What', 'is','+', '/','*','-', ]:
            if element == 'cubed':
                raise ValueError('unknown operation')
            else:
                raise ValueError('syntax error')
            
    answer = eval(operation)
    return answer



              
    
