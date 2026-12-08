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


class _Parser:
    def __init__(self, text):
        self.text = text
        self.pos = 0
        self.length = len(text)

    def _peek(self):
        return self.text[self.pos] if self.pos < self.length else None

    def _advance(self):
        ch = self.text[self.pos]
        self.pos += 1
        return ch

    def parse_root(self):
        if not self.text or self._peek() != "(":
            raise ValueError("tree missing")

        tree = self._parse_tree()
        if self.pos != self.length:
            raise ValueError("tree missing")
        return tree

    def _parse_tree(self):
        if self._peek() != "(":
            raise ValueError("tree missing")
        self._advance()  # consume '('

        if self._peek() != ";":
            raise ValueError("tree with no nodes")

        nodes = []
        while self._peek() == ";":
            nodes.append(self._parse_node())

        variations = []
        while self._peek() == "(":
            variations.append(self._parse_tree())

        if self._peek() != ")":
            raise ValueError("tree missing")
        self._advance()  # consume ')'

        for i in range(len(nodes) - 1):
            nodes[i].children.append(nodes[i + 1])

        nodes[-1].children.extend(variations)
        return nodes[0]

    def _parse_node(self):
        self._advance()  # consume ';'
        properties = {}

        while self._peek() not in (None, ";", "(", ")"):
            key, values = self._parse_property()
            properties[key] = values

        return SgfTree(properties=properties)

    def _parse_property(self):
        key_start = self.pos
        while self._peek() is not None and self._peek() not in ("[", ";", "(", ")"):
            self._advance()

        key = self.text[key_start : self.pos]
        if not key or not key.isupper() or not key.isalpha():
            raise ValueError("property must be in uppercase")

        if self._peek() != "[":
            raise ValueError("properties without delimiter")

        values = []
        while self._peek() == "[":
            values.append(self._parse_value())

        return key, values

    def _parse_value(self):
        self._advance()  # consume '['
        chars = []

        while self.pos < self.length:
            ch = self._advance()
            if ch == "]":
                return "".join(chars)
            if ch == "\\":
                if self.pos >= self.length:
                    raise ValueError("properties without delimiter")
                nxt = self._advance()
                if nxt == "\n":
                    continue
                if nxt.isspace():
                    chars.append(" ")
                else:
                    chars.append(nxt)
            elif ch == "\n":
                chars.append("\n")
            elif ch.isspace():
                chars.append(" ")
            else:
                chars.append(ch)

        raise ValueError("properties without delimiter")


def parse(input_string):
    return _Parser(input_string).parse_root()
    