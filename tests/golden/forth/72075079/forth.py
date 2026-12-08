'''
an incomplete forth evaluator
'''

class StackUnderflowError(Exception):
    pass

PARSE = 1
DEFINE = 2

stack = None

def evaluate(input_data):
    '''
    evaluate an incoming textstream.
    tokens are separated by space characters
    '''
    global stack
    stack = []
    state = PARSE
    user_tokens = {}
    define_word = None
    defining_tokens = []
    for input_string in input_data:
        for token in input_string.upper().split(' '):
            if state == PARSE:
                if token == ':':
                    state = DEFINE
                    continue
                if token == ';':
                    raise ValueError('illegal operation')
                if token in user_tokens.keys():
                    for user_token in user_tokens[token]:
                        parse_token(user_token)
                else:
                    parse_token(token)
    
            elif state == DEFINE:
                if define_word is None:
                    try:
                        int(token)
                        raise ValueError('illegal operation')
                    except ValueError as err:
                        if str(err) == 'illegal operation':
                            raise err from err
                    define_word = token
                    continue
                    
                if token == ';':
                    user_tokens[define_word] = defining_tokens
                    define_word = None
                    defining_tokens = []
                    state = PARSE
                    continue
                    
                if token in user_tokens.keys():
                    # resolving user defined tokens prevents nested definitions
                    defining_tokens.extend(user_tokens[token])
                    continue

                defining_tokens.append(token)
                
            else:
                raise LookupError('unknown interpreter state')
    return stack

def parse_token(token):
    '''
    parser for the language builtins
    legal tokens are : ; + - * / DUP DROP SWAP OVER and base10 numericals
    '''
    
    global stack
    
    try:
        numerical = int(token)
        stack.append(numerical)
        return
    except ValueError:
        pass
    
    if token in ['+','-','*','/',]:
        try:
            operand2 = stack.pop()
            operand1 = stack.pop()
        except IndexError as err:
            raise StackUnderflowError('Insufficient number of items in stack') from err
        try:
            stack.append( eval(f'int({operand1} {token} {operand2})') )
        except ZeroDivisionError as err:
            raise ZeroDivisionError('divide by zero') from err

    elif token == 'SWAP':
        try:
            operand2 = stack.pop()
            operand1 = stack.pop()
        except IndexError as err:
            raise StackUnderflowError('Insufficient number of items in stack') from err
        stack.extend([operand2, operand1])

    elif token == 'DUP':
        try:
            operand = stack[-1]
        except IndexError as err:
            raise StackUnderflowError('Insufficient number of items in stack') from err
        stack.append(operand)

    elif token == 'DROP':
        try:
            stack.pop()
        except IndexError as err:
            raise StackUnderflowError('Insufficient number of items in stack') from err

    elif token == 'OVER':
        try:
            operand = stack[-2]
        except IndexError as err:
            raise StackUnderflowError('Insufficient number of items in stack') from err
        stack.append(operand)

    else:
        raise ValueError('undefined operation')
