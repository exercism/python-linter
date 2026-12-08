from json import dumps


class Tree:
    def __init__(self, label, children=None):
        self.label = label
        self.children = children if children is not None else []

    def __dict__(self):
        return {self.label: [c.__dict__() for c in sorted(self.children)]}

    def __str__(self, indent=None):
        return dumps(self.__dict__(), indent=indent)

    def __lt__(self, other):
        return self.label < other.label

    def __eq__(self, other):
        return self.__dict__() == other.__dict__()

    def _find_node_path(self, target_label):
        if self.label == target_label:
            return [self]
        for child in self.children:
            subpath = child._find_node_path(target_label)
            if subpath is not None:
                return [self] + subpath
        return None

    def _clone(self):
        return Tree(self.label, [child._clone() for child in self.children])

    def from_pov(self, from_node):
        path = self._find_node_path(from_node)
        if path is None:
            raise ValueError("Tree could not be reoriented")

        # Clone nodes along the path so we don't mutate the original tree
        cloned_path = [node._clone() for node in path]

        # Flip edges from bottom to top: make each parent a child of its child
        for i in range(len(cloned_path) - 1, 0, -1):
            child = cloned_path[i]
            parent = cloned_path[i - 1]
            parent.children = [c for c in parent.children if c.label != child.label]
            child.children.append(parent)

        return cloned_path[-1]

    def path_to(self, from_node, to_node):
        reoriented = self.from_pov(from_node)
        path = reoriented._find_node_path(to_node)
        if path is None:
            raise ValueError("No path found")
        return [node.label for node in path]
