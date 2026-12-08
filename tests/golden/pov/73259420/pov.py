
from json import dumps


class Tree:
    def __init__(self, label, children=None):
        self.label = label
        self.children = children if children is not None else []

    def __dict__(self):
        return {
            self.label: [c.__dict__() for c in sorted(self.children)]
        }

    def __str__(self, indent=None):
        return dumps(self.__dict__(), indent=indent)

    def __lt__(self, other):
        return self.label < other.label

    def __eq__(self, other):
        return self.__dict__() == other.__dict__()

    def from_pov(self, from_node):
        def find_path(node, target, path):
            if node.label == target:
                return path + [node]

            for child in node.children:
                result = find_path(child, target, path + [node])
                if result is not None:
                    return result

            return None

        path = find_path(self, from_node, [])

        if path is None:
            raise ValueError("Tree could not be reoriented")

        # Start with the selected node as the root
        new_root = Tree(path[-1].label, list(path[-1].children))

        # Reverse the parent-child relationships
        for i in range(len(path) - 2, -1, -1):
            parent = path[i]
            child = path[i + 1]

            # Preserve siblings, excluding the child on the path
            remaining_children = [
                c for c in parent.children if c.label != child.label
            ]

            parent_copy = Tree(
                parent.label,
                remaining_children
            )

            new_root.children = [parent_copy]
            new_root = parent_copy

        # Rebuild from the selected node
        result = Tree(path[-1].label, list(path[-1].children))
        current = result

        for i in range(len(path) - 2, -1, -1):
            parent = path[i]
            child = path[i + 1]

            remaining = [
                c for c in parent.children if c.label != child.label
            ]

            parent_copy = Tree(parent.label, remaining)
            current.children.append(parent_copy)
            current = parent_copy

        return result

    def path_to(self, from_node, to_node):
        rooted_tree = self.from_pov(from_node)

        def find_path(node, target, path):
            path = path + [node.label]

            if node.label == target:
                return path

            for child in node.children:
                result = find_path(child, target, path)
                if result is not None:
                    return result

            return None

        result = find_path(rooted_tree, to_node, [])

        if result is None:
            raise ValueError("No path found")

        return result
