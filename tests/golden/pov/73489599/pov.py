from json import dumps


class Tree:
    def __init__(self, label, children=None):
        self.label = label
        self.children = children if children is not None else []

    def __dict__(self):
        return {
            self.label: [
                child.__dict__() for child in sorted(self.children)
            ]
        }

    def __str__(self, indent=None):
        return dumps(self.__dict__(), indent=indent)

    def __lt__(self, other):
        return self.label < other.label

    def __eq__(self, other):
        if not isinstance(other, Tree):
            return NotImplemented
        return self.__dict__() == other.__dict__()

    def _connections(self):
        connections = {}

        def visit(node, parent=None):
            connections[node.label] = [
                child.label for child in node.children
            ]

            if parent is not None:
                connections[node.label].append(parent.label)

            for child in node.children:
                visit(child, node)

        visit(self)
        return connections

    def from_pov(self, from_node):
        connections = self._connections()

        if from_node not in connections:
            raise ValueError("Tree could not be reoriented")

        def rebuild(label, parent=None):
            children = [
                rebuild(neighbor, label)
                for neighbor in connections[label]
                if neighbor != parent
            ]
            return Tree(label, children)

        return rebuild(from_node)

    def path_to(self, from_node, to_node):
        reoriented = self.from_pov(from_node)

        def find_path(node):
            if node.label == to_node:
                return [node.label]

            for child in node.children:
                path = find_path(child)
                if path is not None:
                    return [node.label] + path

            return None

        path = find_path(reoriented)

        if path is None:
            raise ValueError("No path found")

        return path