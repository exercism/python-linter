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

    def build_graph(self, graph, parent=None):
        graph[self.label] = []

        if parent is not None:
            graph[self.label].append(parent)
            graph[parent].append(self.label)

        for child in self.children:
            child.build_graph(graph, self.label)

    def find_path(self, graph, start, end, visited=None):
        if visited is None:
            visited = set()

        if start == end:
            return [start]

        visited.add(start)

        for neighbor in graph[start]:
            if neighbor not in visited:
                path = self.find_path(graph, neighbor, end, visited)

                if path is not None:
                    return [start] + path

        return None

    def build_tree(self, graph, node, parent=None):
        children = []

        for neighbor in graph[node]:
            if neighbor != parent:
                children.append(
                    self.build_tree(graph, neighbor, node)
                )

        return Tree(node, children)

    def from_pov(self, from_node):
        graph = {}
        self.build_graph(graph)

        if from_node not in graph:
            raise ValueError("Tree could not be reoriented")

        return self.build_tree(graph, from_node)

    def path_to(self, from_node, to_node):
        graph = {}
        self.build_graph(graph)

        if from_node not in graph:
            raise ValueError("Tree could not be reoriented")

        if to_node not in graph:
            raise ValueError("No path found")

        path = self.find_path(graph, from_node, to_node)

        if path is None:
            raise ValueError("No path found")

        return path