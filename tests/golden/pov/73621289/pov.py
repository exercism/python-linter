
from json import dumps


class Tree:
    def __init__(self, label, children=None):
        self.label = label
        self.children = children if children is not None else []

    def __dict__(self):
        return {
            self.label: [child.__dict__() for child in sorted(self.children)]
        }

    def __str__(self, indent=None):
        return dumps(self.__dict__(), indent=indent)

    def __lt__(self, other):
        return self.label < other.label

    def __eq__(self, other):
        return self.__dict__() == other.__dict__()

    def _build_graph(self):
        graph = {}

        def visit(node, parent=None):
            if node.label in graph:
                raise ValueError("Tree could not be reoriented")

            graph[node.label] = []

            if parent is not None:
                graph[node.label].append(parent)
                graph[parent].append(node.label)

            for child in node.children:
                visit(child, node.label)

        visit(self)
        return graph

    def _find_path(self, graph, start, end):
        if start not in graph or end not in graph:
            return None

        def dfs(current, path):
            if current == end:
                return path

            for neighbor in graph[current]:
                if neighbor not in path:
                    result = dfs(neighbor, path + [neighbor])

                    if result is not None:
                        return result

            return None

        return dfs(start, [start])

    def from_pov(self, from_node):
        graph = self._build_graph()

        path = self._find_path(graph, self.label, from_node)

        if path is None:
            raise ValueError("Tree could not be reoriented")

        def build(node, parent=None):
            children = []

            for neighbor in graph[node]:
                if neighbor != parent:
                    children.append(build(neighbor, node))

            return Tree(node, children)

        return build(from_node)

    def path_to(self, from_node, to_node):
        graph = self._build_graph()

        if from_node not in graph:
            raise ValueError("Tree could not be reoriented")

        path = self._find_path(graph, from_node, to_node)

        if path is None:
            raise ValueError("No path found")

        return path
