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

    def find_path(self, current, target, path):
        path.append(current.label)

        if current.label == target:
            return True

        for child in current.children:
            if self.find_path(child, target, path):
                return True

        path.pop()
        return False

    def from_pov(self, from_node):

        path = []

        if not self.find_path(self, from_node, path):
            raise ValueError("Tree could not be reoriented")

        def build_tree(node, parent=None):
            children = []

            for child in node.children:
                if child != parent:
                    children.append(build_tree(child, node))

            if parent is not None:
                children.append(build_tree(parent, node))

            return Tree(node.label, children)

        # Create an undirected representation of the tree.
        def make_graph(node, graph):
            graph.setdefault(node.label, [])

            for child in node.children:
                graph[node.label].append(child.label)
                graph.setdefault(child.label, []).append(node.label)
                make_graph(child, graph)

        graph = {}
        make_graph(self, graph)

        def rebuild(label, parent=None):
            children = [
                rebuild(child, label)
                for child in graph[label]
                if child != parent
            ]

            return Tree(label, children)

        return rebuild(from_node)

    def path_to(self, from_node, to_node):

        new_tree = self.from_pov(from_node)

        path = []

        if not new_tree.find_path(new_tree, to_node, path):
            raise ValueError("No path found")

        return path