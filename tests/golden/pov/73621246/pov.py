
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

    def from_pov(self, from_node):
        graph = {}

        def build_graph(node, parent=None):
            if node.label in graph:
                raise ValueError("Tree could not be reoriented")

            graph[node.label] = []
            if parent is not None:
                graph[node.label].append(parent.label)
                graph[parent.label].append(node.label)

            for child in node.children:
                build_graph(child, node)

        try:
            build_graph(self)
        except ValueError:
            raise ValueError("Tree could not be reoriented")

        if from_node not in graph:
            raise ValueError("Tree could not be reoriented")

        def build_tree(label, parent=None):
            node = Tree(label)
            for neighbor in sorted(graph[label]):
                if neighbor != parent:
                    node.children.append(build_tree(neighbor, label))
            return node

        return build_tree(from_node)

    def path_to(self, from_node, to_node):
        try:
            root = self.from_pov(from_node)
        except ValueError:
            raise ValueError("Tree could not be reoriented")

        def find_path(node, target, path):
            path = path + [node.label]

            if node.label == target:
                return path

            for child in node.children:
                result = find_path(child, target, path)
                if result is not None:
                    return result

            return None

        path = find_path(root, to_node, [])

        if path is None:
            raise ValueError("No path found")

        return path
