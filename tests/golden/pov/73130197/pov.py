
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

        graph = {}

        def create_graph(node, visited):
            if node.label in visited:
                return

            visited.add(node.label)
            graph.setdefault(node.label, [])

            for child in node.children:
                graph.setdefault(child.label, [])
                graph[node.label].append(child.label)
                graph[child.label].append(node.label)

                create_graph(child, visited)

        create_graph(self, set())

        if from_node not in graph:
            raise ValueError("Tree could not be reoriented")

        def build_tree(label, parent=None):
            children = []

            for neighbor in graph[label]:
                if neighbor != parent:
                    children.append(build_tree(neighbor, label))

            return Tree(label, children)

        return build_tree(from_node)

    def path_to(self, from_node, to_node):

        new_tree = self.from_pov(from_node)

        def find_path(node, target, path):

            path = path + [node.label]

            if node.label == target:
                return path

            for child in node.children:
                result = find_path(child, target, path)

                if result is not None:
                    return result

            return None

        result = find_path(new_tree, to_node, [])

        if result is None:
            raise ValueError("No path found")

        return result
