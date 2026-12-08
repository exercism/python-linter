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
        """Build an undirected adjacency dict: node -> set of neighbors."""
        adj = {}

        def visit(node):
            adj.setdefault(node.label, set())
            for child in node.children:
                adj[node.label].add(child.label)
                adj.setdefault(child.label, set()).add(node.label)
                visit(child)

        visit(self)
        return adj

    def from_pov(self, from_node):
        """Return a new Tree rooted at from_node."""
        adj = self._adjacency()

        if from_node not in adj:
            raise ValueError("Tree could not be reoriented")

        def build(label, parent):
            node = Tree(label, [])
            for neighbor in adj[label]:
                if neighbor != parent:
                    node.children.append(build(neighbor, label))
            node.children.sort()
            return node

        return build(from_node, None)

    def path_to(self, from_node, to_node):
        """Return the path from from_node to to_node as a list of labels."""
        adj = self._adjacency()
    
        if from_node not in adj:
            raise ValueError("Tree could not be reoriented")
        if to_node not in adj:
            raise ValueError("No path found")
    
        from collections import deque
    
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