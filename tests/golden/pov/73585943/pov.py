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

    def _find_path_to_label(self, target_label):
        if self.label == target_label:
            return [self]
        for child in self.children:
            subpath = child._find_path_to_label(target_label)
            if subpath is not None:
                return [self] + subpath
        return None

    def from_pov(self, from_node):
        path = self._find_path_to_label(from_node)
        if path is None:
            raise ValueError("Tree could not be reoriented")

        def clone_without(node, excluded_label):
            return Tree(
                node.label,
                [
                    clone_without(child, excluded_label)
                    for child in node.children
                    if child.label != excluded_label
                ],
            )

        # Start with the target node and its original subtree.
        target = path[-1]
        new_root = clone_without(target, excluded_label=None)

        # Pull each ancestor down as a child of the next node toward `from_node`.
        current_parent = new_root
        for idx in range(len(path) - 1, 0, -1):
            child_in_path = path[idx]
            parent_in_path = path[idx - 1]
            reparented_ancestor = clone_without(
                parent_in_path, excluded_label=child_in_path.label
            )
            current_parent.children.append(reparented_ancestor)
            current_parent = reparented_ancestor

        return new_root

    def path_to(self, from_node, to_node):
        reoriented = self.from_pov(from_node)
        node_path = reoriented._find_path_to_label(to_node)
        if node_path is None:
            raise ValueError("No path found")
        return [node.label for node in node_path]