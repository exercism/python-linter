import re
class StackUnderflowError(Exception):
    def __int__(self,message):
        self.message = message
        super().__init__(message)
_NUMBER_RE = re.compile(r"^-?\d+$")

def _is_number(token):
    return bool(_NUMBER_RE.match(token))

def _trunc_div(a, b):
    q = abs(a) // abs(b)
    return q if (a < 0) == (b < 0) else -q

def _expand(body, definitions):
    expanded = []
    for token in body:
        name = token.lower()
        if name in definitions:
            expanded.extend(definitions[name])
        else:
            expanded.append(token)
    return expanded
    
def evaluate(program):
    definitions = {}
    stack = []
    tokens = []
    for line in program:
        tokens.extend(line.split())
    compiled = []
    i = 0
    while i < len(tokens):
        tok = tokens[i]
        if tok == ":":
            i += 1
            name = tokens[i].lower()
            i += 1
            if _is_number(name):
                raise ValueError("illegal operation")
            body = []
            while tokens[i] != ";":
                body.append(tokens[i])
                i += 1
            i += 1  # 跳过 ";"
            definitions[name] = _expand(body, definitions)
        else:
            compiled.append(tok)
            i += 1
    _run(compiled, stack, definitions)
    return stack
    
def _require(count, stack):
    if len(stack) < count:
        raise StackUnderflowError("Insufficient number of items in stack")
def _run(tokens, stack, definitions):
    for token in tokens:
        name = token.lower()

        if _is_number(name):
            stack.append(int(name))
        elif name in definitions:
            _run(definitions[name], stack, definitions)
        elif name == "+":
            _require(2, stack)
            b = stack.pop()
            a = stack.pop()
            stack.append(a + b)
        elif name == "-":
            _require(2, stack)
            b = stack.pop()
            a = stack.pop()
            stack.append(a - b)
        elif name == "*":
            _require(2, stack)
            b = stack.pop()
            a = stack.pop()
            stack.append(a * b)
        elif name == "/":
            _require(2, stack)
            b = stack.pop()
            a = stack.pop()
            if b == 0:
                raise ZeroDivisionError("divide by zero")
            stack.append(_trunc_div(a, b))
        elif name == "dup":
            _require(1, stack)
            stack.append(stack[-1])
        elif name == "drop":
            _require(1, stack)
            stack.pop()
        elif name == "swap":
            _require(2, stack)
            stack[-1], stack[-2] = stack[-2], stack[-1]
        elif name == "over":
            _require(2, stack)
            stack.append(stack[-2])
        else:
            raise ValueError("undefined operation")
