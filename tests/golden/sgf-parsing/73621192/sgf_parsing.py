
class SgfTree:
    def __init__(self, properties=None, children=None):
        self.properties = properties or {}
        self.children = children or []

    def __eq__(self, other):
        if not isinstance(other, SgfTree):
            return False
        return (
            self.properties == other.properties
            and self.children == other.children
        )

    def __ne__(self, other):
        return not self == other


def parse(input_string):
    if not input_string:
        raise ValueError("tree missing")

    index = 0
    length = len(input_string)

    def parse_value():
        nonlocal index

        if index >= length or input_string[index] != "[":
            raise ValueError("properties without delimiter")

        index += 1
        value = []

        while index < length:
            char = input_string[index]

            if char == "]":
                index += 1
                return "".join(value)

            if char == "\\":
                index += 1

                if index >= length:
                    raise ValueError("properties without delimiter")

                char = input_string[index]

                if char == "\n":
                    index += 1
                    continue

                if char in " \t\f\v":
                    value.append(" ")
                else:
                    value.append(char)

                index += 1
                continue

            if char in " \t\f\v":
                value.append(" ")
            else:
                value.append(char)

            index += 1

        raise ValueError("properties without delimiter")

    def parse_node():
        nonlocal index

        if index >= length or input_string[index] != ";":
            raise ValueError("tree missing")

        index += 1
        properties = {}

        while index < length and input_string[index] not in ";()":
            start = index

            while index < length and input_string[index].isalpha():
                index += 1

            if start == index:
                raise ValueError("properties without delimiter")

            key = input_string[start:index]

            if not key.isupper():
                raise ValueError("property must be in uppercase")

            if key in properties:
                raise ValueError("duplicate property")

            values = []

            while index < length and input_string[index] == "[":
                values.append(parse_value())

            if not values:
                raise ValueError("properties without delimiter")

            properties[key] = values

        return SgfTree(properties)

    def parse_sequence():
        nonlocal index

        nodes = []

        while index < length and input_string[index] == ";":
            nodes.append(parse_node())

        if not nodes:
            raise ValueError("tree with no nodes")

        for i in range(len(nodes) - 1):
            nodes[i].children.append(nodes[i + 1])

        return nodes[0]

    def parse_tree():
        nonlocal index

        if index >= length or input_string[index] != "(":
            raise ValueError("tree missing")

        index += 1

        if index >= length or input_string[index] != ";":
            raise ValueError("tree with no nodes")

        root = parse_sequence()

        while index < length and input_string[index] == "(":
            root.children.append(parse_tree())

        if index >= length or input_string[index] != ")":
            raise ValueError("tree missing")

        index += 1
        return root

    if input_string[index] != "(":
        raise ValueError("tree missing")

    result = parse_tree()

    if index != length:
        raise ValueError("tree missing")

    return result
