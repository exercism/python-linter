from collections import deque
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
        adj = {}
        nodes = {}

        def dfs(node, parent_label):
            nodes[node.label] = node
            adj.setdefault(node.label, [])
            if parent_label is not None:
                adj[node.label].append(parent_label)
            for child in node.children:
                adj[node.label].append(child.label)
                dfs(child, node.label)

        dfs(self, None)
        return adj, nodes

    def from_pov(self, from_node):
        adj, _ = self._build_adjacency()
        if from_node not in adj:
            raise ValueError("Tree could not be reoriented")

        def rebuild(current_label, parent_label):
            children = [
                rebuild(neighbor, current_label)
                for neighbor in adj[current_label]
                if neighbor != parent_label
            ]
            return Tree(current_label, children)

        return rebuild(from_node, None)

    def path_to(self, from_node, to_node):
        adj, _ = self._build_adjacency()
        if from_node not in adj:
            raise ValueError("Tree could not be reoriented")
        if to_node not in adj:
            raise ValueError("No path found")

        if from_node == to_node:
            return [from_node]

        queue = deque([(from_node, [from_node])])
        visited = {from_node}

        while queue:
            current, path = queue.popleft()
            for neighbor in adj[current]:
                if neighbor == to_node:
                    return path + [neighbor]
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append((neighbor, path + [neighbor]))

        raise ValueError("No path found")
        