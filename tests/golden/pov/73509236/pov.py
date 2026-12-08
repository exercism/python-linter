from json import dumps


class Tree:
    def __init__(self, label, children=None):
        self.label = label
        self.children = children if children is not None else []

    def __dict__(self):
        return {
            self.label: [c.__dict__() for c in sorted(self.children)]
        }

    def __str__(self, indent=None):
        return dumps(self.__dict__(), indent=indent)

    def __lt__(self, other):
        return self.label < other.label

    def __eq__(self, other):
        return self.__dict__() == other.__dict__()

    def from_pov(self, from_node):
        path = []

        def find_path(node):
            path.append(node)

            if node.label == from_node:
                return True

            for child in node.children:
                if find_path(child):
                    return True

            path.pop()
            return False

        if not find_path(self):
            raise ValueError("Tree could not be reoriented")

        # Make a copy of the selected node and its children.
        selected = path[-1]

        current = Tree(selected.label, selected.children.copy())

        # Reverse the parent-child relationships.
        for i in range(len(path) - 2, -1, -1):
            parent = path[i]
            child = path[i + 1]

            siblings = [
                node for node in parent.children
                if node is not child
            ]

            new_parent = Tree(parent.label, siblings)
            current.children.append(new_parent)
            current = new_parent

        return Tree(
            path[-1].label,
            path[-1].children.copy()
        ) if len(path) == 1 else self._rebuild_from_path(path)

    def _rebuild_from_path(self, path):
        selected = path[-1]
        root = Tree(selected.label, selected.children.copy())
        current = root

        for i in range(len(path) - 2, -1, -1):
            parent = path[i]
            child = path[i + 1]

            siblings = [
                node for node in parent.children
                if node is not child
            ]

            new_parent = Tree(parent.label, siblings)
            current.children.append(new_parent)
            current = new_parent

        return root

    def path_to(self, from_node, to_node):
        graph = {}

        def build_graph(node, parent=None):
            graph.setdefault(node.label, [])

            if parent is not None:
                graph[node.label].append(parent.label)
                graph[parent.label].append(node.label)

            for child in node.children:
                build_graph(child, node)

        build_graph(self)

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
                    result = find_path(neighbor, target, visited)

                    if result is not None:
                        return [current] + result

            return None

        result = find_path(from_node, to_node, set())

        if result is None:
            raise ValueError("No path found")

        return result
        