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
    if not input_string or input_string[0] != "(":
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
                    break

                char = input_string[index]

                if char == "\n":
                    index += 1
                    continue

            if char == "\n":
                value.append("\n")
            elif char.isspace():
                value.append(" ")
            else:
                value.append(char)

            index += 1

        raise ValueError("properties without delimiter")

    def parse_node():
        nonlocal index

        if index >= length or input_string[index] != ";":
            raise ValueError("tree with no nodes")

        index += 1
        properties = {}

        while index < length and input_string[index] not in ";()":
            key = []

            while index < length and input_string[index].isalpha():
                key.append(input_string[index])
                index += 1

            if not key:
                raise ValueError("properties without delimiter")

            property_name = "".join(key)

            if not property_name.isupper():
                raise ValueError("property must be in uppercase")

            if index >= length or input_string[index] != "[":
                raise ValueError("properties without delimiter")

            values = []

            while index < length and input_string[index] == "[":
                values.append(parse_value())

            if property_name in properties:
                properties[property_name].extend(values)
            else:
                properties[property_name] = values

        return SgfTree(properties)

    def parse_tree():
        nonlocal index

        if index >= length or input_string[index] != "(":
            raise ValueError("tree missing")

        index += 1

        if index >= length or input_string[index] != ";":
            raise ValueError("tree with no nodes")

        root = parse_node()
        current = root

        while index < length:
            char = input_string[index]

            if char == ";":
                child = parse_node()
                current.children.append(child)
                current = child

            elif char == "(":
                child = parse_tree()
                current.children.append(child)

            elif char == ")":
                index += 1
                return root

            else:
                raise ValueError("tree missing")

        raise ValueError("tree missing")

    result = parse_tree()

    if index != length:
        raise ValueError("tree missing")

    return result
