

class Tree:

    def __init__(self, label, children=None):
        self.label = label
        self.children = children if children is not None else []

    def __eq__(self, other):
        return (
            isinstance(other, Tree)
            and self.label == other.label
            and self.children == other.children
        )

    def _find_path(self, target, path=None):
        if path is None:
            path = []

        current_path = path + [self.label]

        if self.label == target:
            return current_path

        for child in self.children:
            result = child._find_path(target, current_path)

            if result is not None:
                return result

        return None

    def _find_node(self, target):
        if self.label == target:
            return self

        for child in self.children:
            result = child._find_node(target)

            if result is not None:
                return result

        return None

    def _copy_tree(self):
        return Tree(
            self.label,
            [child._copy_tree() for child in self.children]
        )

    def path_to(self, from_node, to_node):
        path1 = self._find_path(from_node)

        if path1 is None:
            raise ValueError("Tree could not be reoriented")

        path2 = self._find_path(to_node)

        if path2 is None:
            raise ValueError("No path found")

        i = 0

        while (
            i < len(path1)
            and i < len(path2)
            and path1[i] == path2[i]
        ):
            i += 1

        return path1[:i - 1:-1] + path2[i - 1:]

    def from_pov(self, from_node):
        path = self._find_path(from_node)

        if path is None:
            raise ValueError("Tree could not be reoriented")

        selected = self._find_node(from_node)

        if len(path) > 2:
            children = [
                child._copy_tree()
                for child in reversed(selected.children)
            ]
        else:
            children = [
                child._copy_tree()
                for child in selected.children
            ]

        new_root = Tree(from_node, children)
        current = new_root

        for i in range(len(path) - 2, -1, -1):
            parent = self._find_node(path[i])
            child_name = path[i + 1]

            parent_children = []

            for child in parent.children:
                if child.label != child_name:
                    parent_children.append(child._copy_tree())

            parent_tree = Tree(parent.label, parent_children)

            current.children.append(parent_tree)
            current = parent_tree

        return new_root
