
class StackUnderflowError(Exception):
    pass


def evaluate(input_data):
    stack = []
    user_words = {}

    def execute_word(word):
        word = word.lower()

        # Execute custom words first
        if word in user_words:
            for instruction in user_words[word]:
                execute_word(instruction)
            return

        # Integer values, including negative numbers
        try:
            stack.append(int(word))
            return
        except ValueError:
            pass

        if word == "+":
            if len(stack) < 2:
                raise StackUnderflowError(
                    "Insufficient number of items in stack"
                )
            b = stack.pop()
            a = stack.pop()
            stack.append(a + b)

        elif word == "-":
            if len(stack) < 2:
                raise StackUnderflowError(
                    "Insufficient number of items in stack"
                )
            b = stack.pop()
            a = stack.pop()
            stack.append(a - b)

        elif word == "*":
            if len(stack) < 2:
                raise StackUnderflowError(
                    "Insufficient number of items in stack"
                )
            b = stack.pop()
            a = stack.pop()
            stack.append(a * b)

        elif word == "/":
            if len(stack) < 2:
                raise StackUnderflowError(
                    "Insufficient number of items in stack"
                )

            b = stack.pop()
            a = stack.pop()

            if b == 0:
                raise ZeroDivisionError("divide by zero")

            result = abs(a) // abs(b)
            if (a < 0) != (b < 0):
                result = -result

            stack.append(result)

        elif word == "dup":
            if not stack:
                raise StackUnderflowError(
                    "Insufficient number of items in stack"
                )
            stack.append(stack[-1])

        elif word == "drop":
            if not stack:
                raise StackUnderflowError(
                    "Insufficient number of items in stack"
                )
            stack.pop()

        elif word == "swap":
            if len(stack) < 2:
                raise StackUnderflowError(
                    "Insufficient number of items in stack"
                )
            stack[-1], stack[-2] = stack[-2], stack[-1]

        elif word == "over":
            if len(stack) < 2:
                raise StackUnderflowError(
                    "Insufficient number of items in stack"
                )
            stack.append(stack[-2])

        else:
            raise ValueError("undefined operation")

    if isinstance(input_data, str):
        input_data = [input_data]

    for line in input_data:
        tokens = line.lower().split()
        i = 0

        while i < len(tokens):
            token = tokens[i]

            if token == ":":
                if i + 2 >= len(tokens):
                    raise ValueError("illegal operation")

                name = tokens[i + 1]

                # A number cannot be a definition name
                try:
                    int(name)
                    raise ValueError("illegal operation")
                except ValueError as error:
                    if str(error) == "illegal operation":
                        raise

                try:
                    end = tokens.index(";", i + 2)
                except ValueError:
                    raise ValueError("illegal operation")

                definition = tokens[i + 2:end]

                # Expand existing definitions
                expanded = []
                for item in definition:
                    if item in user_words:
                        expanded.extend(user_words[item])
                    else:
                        expanded.append(item)

                user_words[name] = expanded
                i = end + 1

            else:
                execute_word(token)
                i += 1

    return stack
