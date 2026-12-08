from collections import defaultdict, deque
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

    def _build_adjacency(self):
        adj = defaultdict(list)

        def traverse(node):
            adj[node.label]  # Ensure isolated single-node trees are registered
            for child in node.children:
                adj[node.label].append(child.label)
                adj[child.label].append(node.label)
                traverse(child)

        traverse(self)
        return adj

    def from_pov(self, from_node):
        adj = self._build_adjacency()
        if from_node not in adj:
            raise ValueError("Tree could not be reoriented")

        def build_tree(current_label, parent_label):
            children = [
                build_tree(neighbor, current_label)
                for neighbor in adj[current_label]
                if neighbor != parent_label
            ]
            return Tree(current_label, children)

        return build_tree(from_node, None)

    def path_to(self, from_node, to_node):
        adj = self._build_adjacency()
        if from_node not in adj:
            raise ValueError("Tree could not be reoriented")
        if to_node not in adj:
            raise ValueError("No path found")

        queue = deque([(from_node, [from_node])])
        visited = {from_node}

        while queue:
            current, path = queue.popleft()
            if current == to_node:
                return path

            for neighbor in adj[current]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append((neighbor, path + [neighbor]))

        raise ValueError("No path found")

