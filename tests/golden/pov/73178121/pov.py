
from json import dumps


class Tree:
    def __init__(self, label, children=None):
        self.label = label
        self.children = children if children is not None else []

    def __dict__(self):
        return {
            self.label: [
                c.__dict__() for c in sorted(self.children)
            ]
        }

    def __str__(self, indent=None):
        return dumps(self.__dict__(), indent=indent)

    def __lt__(self, other):
        return self.label < other.label

    def __eq__(self, other):
        return self.__dict__() == other.__dict__()

    def from_pov(self, from_node):
        graph = {}

        def build_graph(node, parent=None):
            graph.setdefault(node.label, [])

            if parent is not None:
                graph[node.label].append(parent)

            for child in node.children:
                graph[node.label].append(child.label)
                build_graph(child, node.label)

        build_graph(self)

        if from_node not in graph:
            raise ValueError("Tree could not be reoriented")

        def rebuild(label, parent=None):
            children = [
                rebuild(neighbor, label)
                for neighbor in graph[label]
                if neighbor != parent
            ]
            return Tree(label, children)

        return rebuild(from_node)

    def path_to(self, from_node, to_node):
        graph = {}

        def build_graph(node, parent=None):
            graph.setdefault(node.label, [])

            if parent is not None:
                graph[node.label].append(parent)

            for child in node.children:
                graph[node.label].append(child.label)
                build_graph(child, node.label)

        build_graph(self)

        if from_node not in graph:
            raise ValueError("Tree could not be reoriented")

        if to_node not in graph:
            raise ValueError("No path found")

        def search(current, target, parent=None):
            if current == target:
                return [current]

            for neighbor in graph[current]:
                if neighbor != parent:
                    result = search(neighbor, target, current)
                    if result is not None:
                        return [current] + result

            return None

        result = search(from_node, to_node)

        if result is None:
            raise ValueError("No path found")

        return result
