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

    def find_node(current_node, label_node):
        if current_node.label == label_node:
            return current_node
        else:
            for child in current_node.children:
                child = child.find_node(label_node)

                if child is not None:
                    return child

    def find_parent(current_node, target_node):
        if target_node in current_node.children:
            return current_node
        else:
            for child in current_node.children:
                child = child.find_parent(target_node)

                if child is not None:
                    return child

    def find_path(current_node, target_node):
        if current_node.label == target_node:
            return [current_node.label]
        else:
            for child in current_node.children:
                child = child.find_path(target_node)

                if child is not None:
                    child.insert(0, current_node.label)
                    return child 

    def from_pov(self, from_node):
        path = self.find_path(from_node)
        
        if path is None:
            raise ValueError("Tree could not be reoriented")

        from_node = self.find_node(from_node)

        nodes = []

        for i in path:
            node = self.find_node(i)
            nodes.append(node)

        parent = self.find_parent(from_node)

        if parent is None:
            return self

        for i in range(len(path) - 1, 0, -1):
            current_node = nodes[i]
            parent_node = nodes[i - 1]

            parent_node.children.remove(current_node)
            current_node.children.append(parent_node)

        return from_node

    def path_to(self, from_node, to_node):
        start_path = self.find_path(from_node)

        if start_path is None:
            raise ValueError("Tree could not be reoriented")

        end_path = self.find_path(to_node)

        if end_path is None:
            raise ValueError("No path found")

        common = None

        for i in start_path:
            if i in end_path:
               common = i

        start_index =  start_path.index(common)
        end_index = end_path.index(common)

        reverse_path = start_path[start_index:]

        reverse_path.reverse()

        destination_path = end_path[end_index + 1:]
        reverse_path.extend(destination_path)

        return reverse_path