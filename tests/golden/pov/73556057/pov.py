
class Tree:
    def __init__(self, label, children=None):
        self.label = label
        self.children = children if children is not None else []

    def __dict__(self):
        return {
            self.label: [
                child.__dict__()
                for child in sorted(self.children, key=lambda node: node.label)
            ]
        }

    def __str__(self, indent=None):
        return str(self.__dict__())

    def __eq__(self, other):
        return isinstance(other, Tree) and self.__dict__() == other.__dict__()

    def _find_path(self, start, end, path=None):
        if path is None:
            path = []

        path = path + [self.label]

        if self.label == start:
            if start == end:
                return path
            return self._search_descendants(start, end, path)

        return self._search_descendants(start, end, path)

    def _search_descendants(self, start, end, path):
        for child in self.children:
            result = child._find_path(start, end, path)
            if result:
                return result
        return None

    def _build_graph(self):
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

    def path_to(self, start, end):
        graph = self._build_graph()

        if start not in graph:
            raise ValueError("Tree could not be reoriented")

        if end not in graph:
            raise ValueError("No path found")

        def find_path(current, target, visited):
            if current == target:
                return [current]

            visited.add(current)

            for neighbor in graph[current]:
                if neighbor not in visited:
                    result = find_path(neighbor, target, visited)
                    if result:
                        return [current] + result

            return None

        result = find_path(start, end, set())

        if result is None:
            raise ValueError("No path found")

        return result

    def from_pov(self, value):
        graph = self._build_graph()

        if value not in graph:
            raise ValueError("Tree could not be reoriented")

        def build_tree(current, parent=None):
            children = [
                build_tree(neighbor, current)
                for neighbor in graph[current]
                if neighbor != parent
            ]

            return Tree(current, children)

        return build_tree(value)
