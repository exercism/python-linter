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
        pass

    def path_to(self, from_node, to_node):
        pass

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

    def _build_graph(self):
        graph = {}

        def visit(node):
            graph.setdefault(node.label, [])

            for child in node.children:
                graph[node.label].append(child.label)
                graph.setdefault(child.label, []).append(node.label)
                visit(child)

        visit(self)
        return graph

    def from_pov(self, from_node):
        graph = self._build_graph()

        if from_node not in graph:
            raise ValueError("Tree could not be reoriented")

        def build(node, parent=None):
            children = [
                build(neighbor, node)
                for neighbor in graph[node]
                if neighbor != parent
            ]
            return Tree(node, children)

        return build(from_node)

    def path_to(self, from_node, to_node):
        graph = self._build_graph()

        if from_node not in graph:
            raise ValueError("Tree could not be reoriented")

        if to_node not in graph:
            raise ValueError("No path found")

        def find_path(current, target, visited):
            if current == target:
                return [current]

            visited.add(current)

            for neighbor in graph[current]:
                if neighbor not in visited:
                    path = find_path(neighbor, target, visited)

                    if path:
                        return [current] + path

            return None

        path = find_path(from_node, to_node, set())

        if path is None:
            raise ValueError("No path found")

        return path
