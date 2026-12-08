
from json import dumps


class Tree:
    def __init__(self, label, children=None):
        self.label = label
        self.children = children if children is not None else []

    def __dict__(self):
        return {
            self.label: [
                child.__dict__()
                for child in sorted(self.children)
            ]
        }

    def __str__(self, indent=None):
        return dumps(self.__dict__(), indent=indent)

    def __lt__(self, other):
        return self.label < other.label

    def __eq__(self, other):
        return self.__dict__() == other.__dict__()

    def build_graph(self):
        graph = {}

        def visit(node, parent=None):
            graph.setdefault(node.label, [])

            if parent is not None:
                graph[node.label].append(parent)
                graph[parent].append(node.label)

            for child in node.children:
                visit(child, node.label)

        visit(self)
        return graph

    def from_pov(self, from_node):
        graph = self.build_graph()

        if from_node not in graph:
            raise ValueError("Tree could not be reoriented")

        def build(label, parent=None):
            node = Tree(label)

            for neighbor in sorted(graph[label]):
                if neighbor != parent:
                    node.children.append(build(neighbor, label))

            return node

        return build(from_node)

    def path_to(self, from_node, to_node):
        graph = self.build_graph()

        if from_node not in graph:
            raise ValueError("Tree could not be reoriented")

        if to_node not in graph:
            raise ValueError("No path found")

        def search(current, target, visited):
            if current == target:
                return [current]

            visited.add(current)

            for neighbor in graph[current]:
                if neighbor not in visited:
                    path = search(neighbor, target, visited)

                    if path:
                        return [current] + path

            return None

        path = search(from_node, to_node, set())

        if path is None:
            raise ValueError("No path found")

        return path
