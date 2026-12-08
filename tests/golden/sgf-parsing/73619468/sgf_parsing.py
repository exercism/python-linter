class SgfTree:
    def __init__(self, properties=None, children=None):
        self.properties = properties or {}
        self.children = children or []

    def __eq__(self, other):
        if not isinstance(other, SgfTree):
            return False
        for key, value in self.properties.items():
            if key not in other.properties:
                return False
            if other.properties[key] != value:
                return False
        for key in other.properties.keys():
            if key not in self.properties:
                return False
        if len(self.children) != len(other.children):
            return False
        for child, other_child in zip(self.children, other.children):
            if child != other_child:
                return False
        return True

    def __ne__(self, other):
        return not self == other



def parse_properties(input_string, i):
    properties = {}

    while i < len(input_string) and input_string[i] not in ";()":
        key = ""

        while i < len(input_string) and input_string[i].isalpha():
            if not input_string[i].isupper():
                raise ValueError("property must be in uppercase")
            key += input_string[i]
            i += 1

        if not key or i >= len(input_string) or input_string[i] != "[":
            raise ValueError("properties without delimiter")

        values = []

        while i < len(input_string) and input_string[i] == "[":
            i += 1
            value = []

            while i < len(input_string):
                char = input_string[i]

                if char == "\\":
                    i += 1
                    if i >= len(input_string):
                        raise ValueError("properties without delimiter")
                    if input_string[i] != "\n":
                        value.append(
                            " " if input_string[i].isspace()
                            else input_string[i]
                        )
                    i += 1

                elif char == "]":
                    i += 1
                    break

                else:
                    value.append(" " if char == "\t" else char)
                    i += 1
            else:
                raise ValueError("properties without delimiter")

            values.append("".join(value))

        properties[key] = values

    return properties, i


def parse(input_string):
    i = 0

    def parse_tree():
        nonlocal i

        if i >= len(input_string) or input_string[i] != "(":
            raise ValueError("tree missing")

        i += 1
        root = None
        current = None

        # Lire la séquence de nœuds
        while i < len(input_string) and input_string[i] == ";":
            i += 1
            properties, i_new = parse_properties(input_string, i)
            i = i_new

            node = SgfTree(properties)

            if root is None:
                root = node
            else:
                current.children.append(node)

            current = node

        if root is None:
            raise ValueError("tree with no nodes")

        # Lire les variations
        while i < len(input_string) and input_string[i] == "(":
            child = parse_tree()
            current.children.append(child)

        if i >= len(input_string) or input_string[i] != ")":
            raise ValueError("tree missing")

        i += 1
        return root

    root = parse_tree()

    if i != len(input_string):
        raise ValueError("tree missing")

    return root
