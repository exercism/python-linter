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

    def _adjacency(self):
        """Treat the tree as an undirected graph: label -> set of neighbour labels."""
        graph = {}
        stack = [self]
        while stack:
            node = stack.pop()
            graph.setdefault(node.label, set())
            for child in node.children:
                graph.setdefault(child.label, set())
                graph[node.label].add(child.label)
                graph[child.label].add(node.label)
                stack.append(child)
        return graph

    def from_pov(self, from_node):
        graph = self._adjacency()
        if from_node not in graph:
            raise ValueError("Tree could not be reoriented")

        def build(label, parent):
            # Every neighbour except the one we came from becomes a child
            return Tree(
                label,
                [build(n, label) for n in sorted(graph[label]) if n != parent],
            )

        return build(from_node, None)

    def path_to(self, from_node, to_node):
        reoriented = self.from_pov(from_node)  # raises if from_node is missing

        def find(node, path):
            path = path + [node.label]
            if node.label == to_node:
                return path
            for child in node.children:
                found = find(child, path)
                if found:
                    return found
            return None

        result = find(reoriented, [])
        if result is None:
            raise ValueError("No path found")
        return result