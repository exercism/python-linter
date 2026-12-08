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
        path = self._find_label_path(self, from_node)
        if path is None:
            raise ValueError("Tree could not be reoriented")
        return self._rebuild_from_path(path)

    def path_to(self, from_node, to_node):
        new_root_tree = self.from_pov(from_node)
        result = new_root_tree._dfs_labels(to_node)
        if result is None:
            raise ValueError("No path found")
        return result

    def _find_label_path(self, current, target, parent_label=None):
        if current.label == target:
            return [current.label]
        for child in current.children:
            sub = self._find_label_path(child, target, current.label)
            if sub is not None:
                return [current.label] + sub
        return None

    def _rebuild_from_path(self, path):
        adj = {}
        self._build_adjacent(self, adj)

        def build(current_label, prev_label):
            kids = []
            for neighbor in adj[current_label]:
                if neighbor != prev_label:
                    kids.append(build(neighbor, current_label))
            return Tree(current_label, kids)

        return build(path[-1], None)

    def _build_adjacent(self, node, adj, parent_label=None):
        if node.label not in adj:
            adj[node.label] = []
        for child in node.children:
            adj[node.label].append(child.label)
            adj[child.label] = adj.get(child.label, []) + [node.label]
            self._build_adjacent(child, adj, node.label)

    def _dfs_labels(self, target_label):
        if self.label == target_label:
            return [self.label]
        for child in self.children:
            res = child._dfs_labels(target_label)
            if res is not None:
                return [self.label] + res
        return None
