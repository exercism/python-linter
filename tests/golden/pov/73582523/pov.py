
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

    def from_pov(self, from_node):
        # Convert the tree into an undirected graph.
        graph = {}

        def build_graph(node, parent=None):
            graph.setdefault(node.label, [])

            if parent is not None:
                graph[node.label].append(parent)
                graph[parent].append(node.label)

            for child in node.children:
                build_graph(child, node.label)

        build_graph(self)

        if from_node not in graph:
            raise ValueError("Tree could not be reoriented")

        # Rebuild the tree with from_node as the root.
        def rebuild(label, parent=None):
            children = [
                rebuild(neighbor, label)
                for neighbor in graph[label]
                if neighbor != parent
            ]

            return Tree(label, children)

        return rebuild(from_node)

    def path_to(self, from_node, to_node):
        # Reorient the tree from the starting node.
        rooted_tree = self.from_pov(from_node)

        # Find the destination using DFS.
        def find_path(node, target, path):
            current_path = path + [node.label]

            if node.label == target:
                return current_path

            for child in node.children:
                result = find_path(child, target, current_path)

                if result is not None:
                    return result

            return None

        result = find_path(rooted_tree, to_node, [])

        if result is None:
            raise ValueError("No path found")

        return result
        
