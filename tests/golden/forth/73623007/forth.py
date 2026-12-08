
import re


class StackUnderflowError(Exception):
    pass


def evaluate(input_data):
    stack = []
    words = {}

    def execute(tokens):
        for token in tokens:
            token = token.lower()

            if token in words:
                execute(words[token])

            elif re.fullmatch(r"-?[0-9]+", token):
                stack.append(int(token))

            elif token in ("+", "-", "*", "/"):
                if len(stack) < 2:
                    raise StackUnderflowError(
                        "Insufficient number of items in stack"
                    )

                b = stack.pop()
                a = stack.pop()

                if token == "+":
                    stack.append(a + b)
                elif token == "-":
                    stack.append(a - b)
                elif token == "*":
                    stack.append(a * b)
                else:
                    if b == 0:
                        raise ZeroDivisionError("divide by zero")
                    stack.append(int(a / b))

            elif token == "dup":
                if not stack:
                    raise StackUnderflowError(
                        "Insufficient number of items in stack"
                    )
                stack.append(stack[-1])

            elif token == "drop":
                if not stack:
                    raise StackUnderflowError(
                        "Insufficient number of items in stack"
                    )
                stack.pop()

            elif token == "swap":
                if len(stack) < 2:
                    raise StackUnderflowError(
                        "Insufficient number of items in stack"
                    )
                stack[-1], stack[-2] = stack[-2], stack[-1]

            elif token == "over":
                if len(stack) < 2:
                    raise StackUnderflowError(
                        "Insufficient number of items in stack"
                    )
                stack.append(stack[-2])

            else:
                raise ValueError("undefined operation")

    for line in input_data:
        tokens = line.lower().split()
        i = 0

        while i < len(tokens):
            if tokens[i] == ":":
                if i + 2 >= len(tokens):
                    raise ValueError("invalid definition")

                name = tokens[i + 1]

                if re.fullmatch(r"-?[0-9]+", name):
                    raise ValueError("illegal operation")

                definition = []
                i += 2

                while i < len(tokens) and tokens[i] != ";":
                    definition.append(tokens[i])
                    i += 1

                if i >= len(tokens):
                    raise ValueError("invalid definition")

                expanded = []

                for word in definition:
                    if word in words:
                        expanded.extend(words[word])
                    else:
                        expanded.append(word)

                words[name] = expanded

            else:
                execute([tokens[i]])

            i += 1

    return stack
