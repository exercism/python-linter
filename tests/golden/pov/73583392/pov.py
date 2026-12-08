from json import dumps


class Tree:
    def __init__(self, label, children=None):
        self.label = label
        self.children = list(children) if children is not None else []

    def __dict__(self):
        return {self.label: [c.__dict__() for c in sorted(self.children)]}

    def __str__(self, indent=None):
        return dumps(self.__dict__(), indent=indent)

    def __lt__(self, other):
        return self.label < other.label

    def __eq__(self, other):
        if not isinstance(other, Tree):
            return NotImplemented
        return self.__dict__() == other.__dict__()

    def _clone(self):
        return Tree(self.label, [child._clone() for child in self.children])

    def _find_node_path(self, target):
        if self.label == target:
            return [self]
        for child in self.children:
            subpath = child._find_node_path(target)
            if subpath is not None:
                return [self, *subpath]
        return None

    def from_pov(self, from_node):
        path = self._find_node_path(from_node)
        if path is None:
            raise ValueError("Tree could not be reoriented")

        reparented = None
        for idx, node in enumerate(path):
            next_node = path[idx + 1] if idx + 1 < len(path) else None
            children = [
                child._clone() for child in node.children if child is not next_node
            ]
            if reparented is not None:
                children.append(reparented)
            reparented = Tree(node.label, children)

        return reparented

    def path_to(self, from_node, to_node):
        reoriented = self.from_pov(from_node)
        node_path = reoriented._find_node_path(to_node)
        if node_path is None:
            raise ValueError("No path found")
        return [node.label for node in node_path]