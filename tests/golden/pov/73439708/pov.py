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

    def _graph(self):
        graph = {}

        def walk(node):
            graph.setdefault(node.label, [])
            for child in node.children:
                graph[node.label].append(child.label)
                graph.setdefault(child.label, []).append(node.label)
                walk(child)
        walk(self)
        return graph

    def from_pov(self, from_node):
        graph = self._graph()
        if from_node not in graph:
            raise ValueError("Tree could not be reoriented")

        def build(label, parent):
            return Tree(label, [build(n, label) for n in graph[label] if n != parent])
        return build(from_node, None)

    def path_to(self, from_node, to_node):
        graph = self._graph()
        if from_node not in graph:
            raise ValueError("Tree could not be reoriented")
        if to_node not in graph:
            raise ValueError("No path found")
        stack = [(from_node, [from_node])]
        seen = {from_node}
        while stack:
            label, path = stack.pop()
            if label == to_node:
                return path
            for n in graph[label]:
                if n not in seen:
                    seen.add(n)
                    stack.append((n, path + [n]))
        raise ValueError("No path found")
