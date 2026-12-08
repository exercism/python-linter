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

    def _adjacency(self):
        # Undirected view of the tree: label -> list of neighbouring labels
        adjacency = {}

        def walk(node):
            adjacency.setdefault(node.label, [])
            for child in node.children:
                adjacency.setdefault(child.label, [])
                adjacency[node.label].append(child.label)
                adjacency[child.label].append(node.label)
                walk(child)

        walk(self)
        return adjacency

    def from_pov(self, from_node):
        adjacency = self._adjacency()
        if from_node not in adjacency:
            raise ValueError("Tree could not be reoriented")

        def build(label, parent):
            return Tree(
                label,
                [build(n, label) for n in adjacency[label] if n != parent],
            )

        return build(from_node, None)

    def path_to(self, from_node, to_node):
        # Raises "Tree could not be reoriented" if from_node is missing
        root = self.from_pov(from_node)

        def find(node, path):
            path = path + [node.label]
            if node.label == to_node:
                return path
            for child in node.children:
                found = find(child, path)
                if found:
                    return found
            return None

        result = find(root, [])
        if result is None:
            raise ValueError("No path found")
        return result