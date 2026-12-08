from copy import deepcopy


class Zipper:
    def __init__(self, tree, path=None):
        self.tree = tree
        self.path = path if path is not None else []

    @staticmethod
    def from_tree(tree):
        return Zipper(deepcopy(tree))

    def _focus(self):
        node = self.tree

        for direction in self.path:
            if node is None:
                return None
            node = node[direction]

        return node

    def value(self):
        node = self._focus()
        return node["value"]

    def set_value(self, value):
        new_tree = deepcopy(self.tree)
        node = new_tree

        for direction in self.path:
            node = node[direction]

        node["value"] = value

        return Zipper(new_tree, self.path.copy())

    def left(self):
        node = self._focus()

        if node is None or node["left"] is None:
            return None

        return Zipper(self.tree, self.path + ["left"])

    def set_left(self, tree):
        new_tree = deepcopy(self.tree)
        node = new_tree

        for direction in self.path:
            node = node[direction]

        node["left"] = deepcopy(tree)

        return Zipper(new_tree, self.path.copy())

    def right(self):
        node = self._focus()

        if node is None or node["right"] is None:
            return None

        return Zipper(self.tree, self.path + ["right"])

    def set_right(self, tree):
        new_tree = deepcopy(self.tree)
        node = new_tree

        for direction in self.path:
            node = node[direction]

        node["right"] = deepcopy(tree)

        return Zipper(new_tree, self.path.copy())

    def up(self):
        if not self.path:
            return None

        return Zipper(self.tree, self.path[:-1])

    def to_tree(self):
        return deepcopy(self.tree)