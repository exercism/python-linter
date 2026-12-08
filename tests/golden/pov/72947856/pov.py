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

        def connect(node, parent=None):
            graph.setdefault(node.label, [])

            if parent is not None:
                graph[node.label].append(parent.label)
                graph[parent.label].append(node.label)

            for child in node.children:
                connect(child, node)

        connect(self)
        return graph

    def path_to(self, from_node, to_node):
        graph = self._build_graph()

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
                    result = search(neighbor, target, visited)
                    if result is not None:
                        return [current] + result

            return None

        result = search(from_node, to_node, set())

        if result is None:
            raise ValueError("No path found")

        return result

    def from_pov(self, from_node):
        graph = self._build_graph()

        if from_node not in graph:
            raise ValueError("Tree could not be reoriented")

        def find_node(node, label):
            if node.label == label:
                return node

            for child in node.children:
                result = find_node(child, label)
                if result is not None:
                    return result

            return None

        nodes = {}

        def collect(node):
            nodes[node.label] = node
            for child in node.children:
                collect(child)

        collect(self)

        def rebuild(label, parent=None):
            children = []

            for neighbor in graph[label]:
                if neighbor != parent:
                    children.append(rebuild(neighbor, label))

            return Tree(label, children)

        return rebuild(from_node)