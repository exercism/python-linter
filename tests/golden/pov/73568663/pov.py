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

    def _find_path_nodes(self, target_label):
        if self.label == target_label:
            return [self]

        for child in self.children:
            sub_path = child._find_path_nodes(target_label)
            if sub_path:
                return [self] + sub_path

        return []

    def from_pov(self, from_node):
        path = self._find_path_nodes(from_node)
        if not path:
            raise ValueError("Tree could not be reoriented")

        target = path[-1]
        attach_to = Tree(target.label, list(target.children))
        parent_attach = attach_to

        for idx in range(len(path) - 1, 0, -1):
            child_node = path[idx]
            parent_node = path[idx - 1]
            remaining_children = [
                Tree(c.label, list(c.children))
                for c in parent_node.children
                if c is not child_node
            ]
            next_parent = Tree(parent_node.label, remaining_children)
            parent_attach.children.append(next_parent)
            parent_attach = next_parent

        return attach_to

    def path_to(self, from_node, to_node):
        if not self._find_path_nodes(from_node):
            raise ValueError("Tree could not be reoriented")
        if not self._find_path_nodes(to_node):
            raise ValueError("No path found")

        reoriented = self.from_pov(from_node)
        target_path = reoriented._find_path_nodes(to_node)
        if not target_path:
            raise ValueError("No path found")

        return [node.label for node in target_path]