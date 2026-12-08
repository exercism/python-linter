UNSUPPORTED = ['cubed']
def answer(question):

    parsed = parser(question)
    print(parsed)
    #result = simple_eval(parsed[0:2][0])
    #result = simple_eval(parsed)
    expr = ''
    result = 0
    try:
        for i in range (min(3,len(parsed))):
            expr +=  parsed[i]

        result = eval(expr)
        expr = ''

        for j in range(3,len(parsed)):
            expr +=  parsed[j]
            if j%2==0:
                print (expr)
                expr = str(result)+expr
                result = eval(expr)
                expr = ''
    except:
        raise ValueError('syntax error')
    

    return result
   


    

def parser(question):
    question = question.replace('?','')
    parsed =[[word,'unknown'] for word in question.split() ]
    for index,word in enumerate(parsed):
        if word[0].lstrip('-').isnumeric():
            word[1] = 'number'
        if word[0] in ('plus','minus'):
            word[1] = 'operator'
        if word[0] in ('multiplied','divided') and parsed[index+1][0] == 'by':
            word[1] = 'operator1'
            parsed[index+1][1] = 'operator2'
        if word[0] in UNSUPPORTED:
            word[1] = 'unsupported'

    #print(parsed)

            
    if all(value[1] == 'unknown' for value in parsed):
        raise ValueError ('syntax error')
    if any(value[1] == 'unsupported' for value in parsed):
        raise ValueError ('unknown operation')
    
    for index,word in enumerate (parsed):
        if word[1] == 'operator1' and  parsed[index+1][1] !='operator2':
            raise ValueError ('syntax error')
        if (word[1] == 'operator' or word[1] == 'operator1') and (index ==0 or  parsed[index-1][1]!='number'):
            raise ValueError ('syntax error')
        if (word[1] == 'operator' or word[1] == 'operator2') and (index ==len(parsed)-1 or  parsed[index+1][1]!='number'):
            raise ValueError ('syntax error')
        if word[1] == 'number' and  index< len(parsed)-1 and parsed[index+1][1]=='number' :
            raise ValueError ('syntax error')

        
    parsed_int = [word for word in parsed if (word[1]!='unknown'and word[1]!='operator2')]
    parsed_final = []
    for word in parsed_int:
        if word[1] =='number':
            parsed_final.append (word[0])
        if word[0] =='plus':
            parsed_final.append ('+')
        if word[0] =='minus':
            parsed_final.append ('-')
        if word[0] =='multiplied':
            parsed_final.append ('*')
        if word[0] =='divided':
            parsed_final.append ('/')


    return parsed_final
