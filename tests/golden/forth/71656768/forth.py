class StackUnderflowError(Exception):
    """Exception raised when Stack is not full.

    message: explanation of the error.
    """

    def __init__(self, message):
        self.message = message


def evaluate(input_data):
    stack = []
    definitions = {}

    def pop(n=1):
        if len(stack) < n:
            raise StackUnderflowError("Insufficient number of items in stack")
        popped = stack[-n:]
        del stack[-n:]
        return popped

    def is_number(token):
        try:
            int(token)
            return True
        except ValueError:
            return False

    def expand(tokens):
        expanded = []
        for token in tokens:
            token_lower = token.lower()
            if token_lower in definitions:
                expanded.extend(definitions[token_lower])
            else:
                expanded.append(token)
        return expanded

    def execute(tokens):
        for token in tokens:
            token_lower = token.lower()

            if is_number(token):
                stack.append(int(token))
            elif token_lower in definitions:
                execute(definitions[token_lower])
            elif token_lower == "+":
                a, b = pop(2)
                stack.append(a + b)
            elif token_lower == "-":
                a, b = pop(2)
                stack.append(a - b)
            elif token_lower == "*":
                a, b = pop(2)
                stack.append(a * b)
            elif token_lower == "/":
                a, b = pop(2)
                if b == 0:
                    raise ZeroDivisionError("divide by zero")
                stack.append(int(a / b))
            elif token_lower == "dup":
                a, = pop(1)
                stack.extend([a, a])
            elif token_lower == "drop":
                pop(1)
            elif token_lower == "swap":
                a, b = pop(2)
                stack.extend([b, a])
            elif token_lower == "over":
                a, b = pop(2)
                stack.extend([a, b, a])
            else:
                raise ValueError("undefined operation")

    for line in input_data:
        tokens = line.split()
        i = 0
        while i < len(tokens):
            token = tokens[i]
            if token == ":":
                end = tokens.index(";", i)
                word_name = tokens[i + 1].lower()
                if is_number(word_name):
                    raise ValueError("illegal operation")
                definition_tokens = tokens[i + 2:end]
                definitions[word_name] = expand(definition_tokens)
                i = end + 1
            else:
                execute([token])
                i += 1

    return stack