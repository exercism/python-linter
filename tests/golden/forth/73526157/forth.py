"""这个文件用于实现一个非常简单的 Forth 子集的求值器。"""

class StackUnderflowError(Exception):
    """Exception raised when Stack is not full.
       message: explanation of the error.
    """
    def __init__(self, message):
        self.message = message


def evaluate(input_data):
    """这个函数传入一个字符串列表，要求输出字符串描述的"""
    stack = []
    user_word = {}    # 用来存自定义的词汇，例如{"FOO": ["10"]}

    # 因为传入的是列表，我们要把列表里的多行代码拼起来按空格切分
    tokens = []
    for line in input_data:
        tokens.extend(line.upper().split())

    i = 0

    while i < len(tokens):
        token = tokens[i]
        # 1. 遇到冒号，开始收集定义
        if token == ":":
            word_name = tokens[i + 1]

            # 如果这个词名是数字，抛出 undefined operation
            if word_name.lstrip("-").isdigit():
                raise ValueError("illegal operation")

            definition = []
            j = i + 2
            # 一直收集，直到遇到分号
            while j < len(tokens) and tokens[j] != ";":
                # 遇到已存在的自定义词，立即展开
                if tokens[j] in user_word:
                    definition.extend(user_word[tokens[j]])
                else:
                    definition.append(tokens[j])
                j += 1

            # 存入字典
            user_word[word_name] = definition
            i = j + 1    # 跳过结束的分号
            continue

        # 2. 如果遇到的词是自定义词，把它展开（相当于执行它的定义）
        if token in user_word:
            # 把字典里存的代码片段，插回要执行的队列里
            tokens[i:i+1] = user_word[token]
            continue
        # 3. 常规数字、运算符、栈操作处理......
        elif token.lstrip("-").isdigit():
            stack.append(int(token))
        # 处理算术运算符
        elif token in ["+", "-", "*", "/"]:
            if len(stack) < 2:
                raise StackUnderflowError("Insufficient number of items in stack")
            # 注意出栈顺序，先出来的是右操作数，后出来的是左操作数
            b = stack.pop()
            a = stack.pop()

            if token == "+":
                stack.append(a + b)
            elif token == "-":
                stack.append(a - b)
            elif token == "*":
                stack.append(a * b)
            elif token == "/":
                if b == 0:
                    raise ZeroDivisionError("divide by zero")
                # Forth 的除法是截断取整（向 0 靠拢），用int(a/b)最安全
                stack.append(int(a / b))
        elif token == "DUP":
            if len(stack) < 1:
                raise StackUnderflowError("Insufficient number of items in stack")
            stack.append(stack[-1])
        elif token == "DROP":
            if len(stack) < 1:
                raise StackUnderflowError("Insufficient number of items in stack")
            stack.pop()
        elif token == "SWAP":
            if len(stack) < 2:
                raise StackUnderflowError("Insufficient number of items in stack")
            stack[-1], stack[-2] = stack[-2], stack[-1]
        elif token == "OVER":
            if len(stack) < 2:
                raise StackUnderflowError("Insufficient number of items in stack")
            stack.append(stack[-2])
        else:
            raise ValueError("undefined operation")

        i += 1
    return stack