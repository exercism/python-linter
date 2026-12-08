

class Zipper:
    def __init__(self, value, left=None, right=None, parent=None):
        self._value = value
        self._left = left
        self._right = right
        self._parent = parent

        if self._left is not None:
            self._left._parent = self

        if self._right is not None:
            self._right._parent = self

    @classmethod
    def from_tree(cls, tree):
        if tree is None:
            return None

        left = cls.from_tree(tree["left"])
        right = cls.from_tree(tree["right"])

        return cls(tree["value"], left, right)

    def value(self):
        return self._value

    def set_value(self, value):
        self._value = value
        return self

    def left(self):
        return self._left

    def right(self):
        return self._right

    def up(self):
        return self._parent

    def set_left(self, tree):
        self._left = self.from_tree(tree)

        if self._left is not None:
            self._left._parent = self

        return self

    def set_right(self, tree):
        self._right = self.from_tree(tree)

        if self._right is not None:
            self._right._parent = self

        return self

    def to_tree(self):
        root = self

        # Move to the root node
        while root._parent is not None:
            root = root._parent

        return root._build_tree()

    def _build_tree(self):
        return {
            "value": self._value,
            "left": self._left._build_tree() if self._left else None,
            "right": self._right._build_tree() if self._right else None
        }
