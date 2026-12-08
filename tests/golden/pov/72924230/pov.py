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

    def _find_path(self, start, end):
        """Return list of labels from start to end, or None."""
        if start == end:
            return [start]

        # BFS over undirected tree
        def neighbors(label):
            # find parent/children via DFS from root
            pass

        # Build adjacency by traversing from self
        adj = {}

        def build(node):
            if node.label not in adj:
                adj[node.label] = []
            for child in node.children:
                adj[node.label].append(child.label)
                adj.setdefault(child.label, []).append(node.label)
                build(child)

        build(self)

        if start not in adj or end not in adj:
            return None

        # BFS
        from collections import deque
        prev = {start: None}
        q = deque([start])
        while q:
            cur = q.popleft()
            if cur == end:
                path = []
                while cur is not None:
                    path.append(cur)
                    cur = prev[cur]
                return path[::-1]
            for nxt in adj[cur]:
                if nxt not in prev:
                    prev[nxt] = cur
                    q.append(nxt)
        return None

    def _build_from_path(self, path, adj):
        """Build a Tree rooted at path[0] following the path."""
        from collections import deque

        # BFS from path[0], but we need the specific structure:
        # path[0] root; next in path becomes its child, etc.
        # We'll do a BFS orienting edges away from path[0], but the
        # nodes on the path must form the chain.
        # Simpler: build tree by BFS from path[0] over adjacency.
        visited = {path[0]}
        root = Tree(path[0])

        # For each node, assign children = neighbors except parent
        # But we need to be careful with the path: it's automatically
        # satisfied because BFS from path[0] over the tree graph gives
        # a valid rooted tree; the path is the unique path.
        def build(label, parent):
            node = Tree(label)
            for nb in adj[label]:
                if nb != parent:
                    node.children.append(build(nb, label))
            return node

        # But this would rebuild the whole tree in the same shape.
        # We need to orient edges away from path[0]. Since the graph is
        # a tree, orienting away from path[0] is well-defined.
        def orient(label, parent):
            node = Tree(label)
            for nb in adj[label]:
                if nb != parent:
                    node.children.append(orient(nb, label))
            return node

        # However, the expected tree for path_to isn't needed.
        # For from_pov, we build tree rooted at from_node.
        return orient(path[0], None)

    def from_pov(self, from_node):
        path = self._find_path(self.label, from_node)
        if path is None:
            raise ValueError("Tree could not be reoriented")

        # Build adjacency
        adj = {}

        def build(node):
            adj.setdefault(node.label, [])
            for child in node.children:
                adj[node.label].append(child.label)
                adj.setdefault(child.label, []).append(node.label)
                build(child)

        build(self)

        def orient(label, parent):
            node = Tree(label)
            for nb in adj[label]:
                if nb != parent:
                    node.children.append(orient(nb, label))
            return node

        return orient(from_node, None)

    def path_to(self, from_node, to_node):
        # Check source exists
        adj = {}

        def build(node):
            adj.setdefault(node.label, [])
            for child in node.children:
                adj[node.label].append(child.label)
                adj.setdefault(child.label, []).append(node.label)
                build(child)

        build(self)

        if from_node not in adj:
            raise ValueError("Tree could not be reoriented")

        path = self._find_path(from_node, to_node)
        if path is None:
            raise ValueError("No path found")
        return path